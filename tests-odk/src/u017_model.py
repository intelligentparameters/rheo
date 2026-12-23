# -*- coding: utf-8 -*-
"""RHEO 0.3.0: the calculation behind the results of the worked example (u017), so that every stored model result follows
from the recorded inputs and settings (final checklist recheck, 16 Oct 2026). All data fictional.

The model is read from the records, not typed in here. For a model run it takes:
  - the settings recorded on the model version: time horizon (has time horizon), cycle length (has cycle length), annual
    discount rates for costs and outcomes, currency, price year and perspective (under perspective);
  - the value of every parameter from the estimate or assumption that the run's assignments select or adopt.
Structure (also stated on each model version as its rationale): a cohort state-transition (Markov) model with three states,
stable disease, progressed disease and dead, and yearly cycles. Everyone starts in stable disease. In each cycle, death from
other causes (background mortality) applies to both live states; survivors in stable disease then progress with the
annual probability of progression. Zelvatrine changes that probability to the zelvatrine-arm probability, and is taken
(and paid for, at its annual drug cost) only by people in stable disease, for at most the treatment effect duration;
treatment stops at progression or when that duration ends (the stopping rule). Each progression causes one emergency
admission. Costs of care in each state and utilities apply to the people in the state at the start of each cycle (no
half-cycle correction), discounted to the start of the model. Dead is absorbing.
Results: total cost and total QALYs per option, incremental cost and QALYs (zelvatrine minus standard care), the ICER and
the incremental net monetary benefit at the threshold THR1. The probabilistic run draws from the recorded distributions
(draw set, number of draws and seed recorded), with the two utilities joined by a Gaussian copula at the recorded rank
correlation, PR005 recalculated in each draw from PR002 and HR001, and the inputs held fixed that the assignments say are fixed.

Run: python src/u017_model.py            prints recorded and recomputed results
     python src/u017_model.py --write    writes the recomputed values into examples/rheo-example-u017.ttl and -uncertainty.ttl
run_demo.py imports compute() and checks that every stored result equals the recomputation within its rounding."""
import math, os, re, sys
import numpy as np
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
R = Namespace("https://healtheconomics.wiki/ontologies/rheo/RHEO_"); EX = Namespace("https://healtheconomics.wiki/ontologies/rheo/example/")
PR = Namespace("http://purl.obolibrary.org/obo/rheo/profile#")   # application profile (audit round 2 fix, F5)
OBOX = Namespace("http://purl.obolibrary.org/obo/")
def num(g, x):
    """The data item's own value, through its OBI value specification."""
    return next((g.value(v, OBOX.OBI_0001937) for v in g.objects(x, OBOX.OBI_0001938)), None)
def partval(g, x, stato):
    """The value of the part of x typed with the STATO class."""
    return next((num(g, p) for p in g.objects(x, OBOX.BFO_0000051) if (p, RDF.type, stato) in g), None)
def family(g, unc):
    """The distribution family: the type of the part that has no value specification."""
    return next((t for p in g.objects(unc, OBOX.BFO_0000051) if g.value(p, OBOX.OBI_0001938) is None for t in g.objects(p, RDF.type)), None)
FILES = ["examples/rheo-example-u017.ttl", "examples/rheo-example-uncertainty.ttl", "examples/scenarios/shared.ttl"]
ZEL, SC = EX.I001, EX.I002

def load():
    g = Graph()
    for f in FILES: g.parse(os.path.join(PKG, f), format="turtle")
    return g
def years(d):   # ISO 8601 duration in whole years, such as P40Y
    m = re.fullmatch(r"P(\d+)Y", str(d)); return int(m.group(1))
def inputs(g, run):
    """Parameter values of a run, by parameter IRI, from the bases its assignments select or adopt."""
    vals, basis = {}, {}
    for a in g.objects(run, R["1000018"]):
        p = g.value(a, R["1000012"]); b = g.value(a, R["1000010"]) or g.value(a, R["1000011"])
        vals[p] = float(num(g, b)); basis[p] = b
    return vals, basis
def settings(g, run):
    mv = g.value(run, R["1000017"])
    return {"version": mv, "horizon": years(g.value(mv, PR.timeHorizon)), "cycle": years(g.value(mv, PR.cycleLength)),
            "dc": float(g.value(mv, PR.costDiscountRate)), "do": float(g.value(mv, PR.outcomeDiscountRate)),
            "currency": str(g.value(mv, PR.currencyCode)), "price_year": str(g.value(mv, PR.priceYear)), "perspective": g.value(mv, R["1000049"])}
def markov(v, s, zel):
    """Discounted total cost and QALYs per person for one option."""
    P = lambda name: v[EX[name]]
    stable, prog, cost, qaly = 1.0, 0.0, 0.0, 0.0
    duration = int(round(P("PAR_effect_duration")))
    for t in range(0, s["horizon"], s["cycle"]):
        dfc, dfo = 1 / (1 + s["dc"]) ** t, 1 / (1 + s["do"]) ** t
        on_treatment = zel and t < duration
        p_prog = P("PAR_p_progress_zel") if on_treatment else P("PAR_p_progress_sc")
        qaly += (stable * P("PAR_u_stable") + prog * P("PAR_u_progressed")) * dfo
        c = stable * P("PAR_c_state_stable") + prog * P("PAR_c_state_progressed")
        if on_treatment: c += stable * P("PAR_c_zel_drug")
        survive = 1 - P("PAR_p_death_bg")
        progressions = stable * survive * p_prog
        c += progressions * P("PAR_c_admission")
        cost += c * dfc
        stable, prog = stable * survive * (1 - p_prog), prog * survive + progressions
    return cost, qaly
def deterministic(g, run, threshold):
    v, _ = inputs(g, run); s = settings(g, run)
    cz, qz = markov(v, s, True); cs, qs = markov(v, s, False)
    dc, dq = cz - cs, qz - qs
    return {"total cost zel": cz, "total cost sc": cs, "total QALYs zel": qz, "total QALYs sc": qs, "incremental cost": dc, "incremental QALYs": dq,
            "icer": dc / dq, "nmb": threshold * dq - dc}
def psa(g, run, threshold):
    """Probability that zelvatrine is cost-effective at the threshold, from the recorded draw set."""
    from scipy import stats
    v, basis = inputs(g, run); s = settings(g, run)
    ds = next(g.subjects(R["1000115"], run)); n = int(g.value(ds, PR.drawCount)); seed = int(str(g.value(ds, PR.randomSeed)))
    rng = np.random.default_rng(seed)
    def params(unc): return {str(g.value(p, PR.parameterName)): float(num(g, p)) for p in g.objects(unc, R["1000111"])}
    def dist(unc, u):
        fam = str(family(g, unc)); q = params(unc)
        if fam.endswith("0000177"): return stats.beta.ppf(u, q["alpha"], q["beta"])
        if fam.endswith("0000268"): return stats.gamma.ppf(u, q["shape"], scale=q["scale"])
        if fam.endswith("0000438"): return stats.lognorm.ppf(u, q["sdlog"], scale=math.exp(q["meanlog"]))
        raise SystemExit("no sampler for " + fam)
    drawn = set(g.subjects(R["1000114"], ds))
    corr = {}   # Gaussian copula at the recorded rank correlations
    for c in g.subjects(RDF.type, R["0000142"]):
        a, b = sorted(g.objects(c, R["1000113"]), key=str)
        if a in drawn and b in drawn: corr[(a, b)] = 2 * math.sin(math.pi * float(partval(g, c, OBOX.STATO_0000142)) / 6)
    order = sorted(drawn, key=str); k = len(order)
    cov = np.eye(k)
    for (a, b), r in corr.items():
        i, j = order.index(a), order.index(b); cov[i, j] = cov[j, i] = r
    z = rng.multivariate_normal(np.zeros(k), cov, size=n); u = stats.norm.cdf(z)
    samples = {unc: dist(unc, u[:, i]) for i, unc in enumerate(order)}
    hr = next(b for b in g.subjects(RDF.type, R["0000018"]) if g.value(b, R["1000006"]) in drawn)
    wins = 0
    for d in range(n):
        vd = dict(v)
        for p, b in basis.items():
            unc = g.value(b, R["1000006"])
            if unc in samples: vd[p] = float(samples[unc][d])
        # PR005 is not drawn on its own: recalculated from the drawn PR002 and HR001 in each draw
        hr_d = float(samples[g.value(hr, R["1000006"])][d]); p_sc = vd[EX.PAR_p_progress_sc]
        vd[EX.PAR_p_progress_zel] = 1 - math.exp(math.log(1 - p_sc) * hr_d)
        cz, qz = markov(vd, s, True); cs, qs = markov(vd, s, False)
        wins += (threshold * (qz - qs) - (cz - cs)) > 0
    return wins / n

# which stored result holds which quantity, by run (measure, option or comparison)
STORED = {
    "RUN002": {"R012": "total cost zel", "R013": "total cost sc", "R014": "total QALYs zel", "R015": "total QALYs sc",
               "R008": "incremental cost", "R006": "incremental QALYs", "R005": "icer", "R016": "nmb"},
    "RUN003": {"R017": "total cost zel", "R018": "total cost sc", "R019": "total QALYs zel", "R020": "total QALYs sc",
               "R010": "incremental cost", "R009": "incremental QALYs", "R007": "icer", "R021": "nmb"},
    "RUN002P": {"R011": "probability cost-effective"}}
ROUND = {"total cost zel": 0, "total cost sc": 0, "incremental cost": 0, "icer": 0, "nmb": 0, "total QALYs zel": 3, "total QALYs sc": 3,
         "incremental QALYs": 3, "probability cost-effective": 3}
def compute(g=None):
    """Recomputed value of every stored result of the worked example, rounded as stored: {result IRI: (value, decimals)}."""
    g = g or load()
    thr = float(num(g, EX.THR1))
    out = {}
    for run, results in STORED.items():
        vals = {"probability cost-effective": psa(g, EX[run], thr)} if run == "RUN002P" else deterministic(g, EX[run], thr)
        for rid, key in results.items():
            out[EX[rid]] = (round(vals[key], ROUND[key]), ROUND[key])
    return out

if __name__ == "__main__":
    g = load(); res = compute(g)
    for iri, (v, d) in sorted(res.items(), key=lambda x: str(x[0])):
        print(f"{str(iri).rsplit('/', 1)[-1]:6} stored {num(g, iri)!s:>12}  recomputed {v}")
    if "--write" in sys.argv:
        for fn in FILES[:2]:
            p = os.path.join(PKG, fn); t = open(p, encoding="utf-8").read()
            for iri, (v, d) in res.items():
                rid = str(iri).rsplit("/", 1)[-1]
                pat = re.compile(r"(ex:" + re.escape(rid) + r" a rheo:0000032 ;.*?obo:OBI_0001938 \[ a obo:OBI_0001931 ; obo:OBI_0001937 )([-0-9.eE]+)( \])", re.S)
                t = pat.sub(lambda m: m.group(1) + (f"{v:.{d}f}" if d else f"{int(v)}") + m.group(3), t, count=1)
            open(p, "w", encoding="utf-8").write(t)
        print("written")
