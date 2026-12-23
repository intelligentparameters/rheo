# -*- coding: utf-8 -*-
"""RHEO 0.5.1 worked evaluation (review point 9). All data fictional.

    python worked_evaluation.py

Part 1 traces one complete result, the version 2.0 base-case ICER R005, back through its model run, its parameter
assignments, the estimates and assumptions they rest on, the evidence and sources behind those, and the uncertainty
recorded for them. Part 2 plants errors one at a time in a copy of the records, reruns every check (the core record
rules, the RNI and uncertainty module rules, OWL 2 RL reasoning and the RNI rule) and reports which check catches each
error. Each error runs in its own process. Writes worked-evaluation-report.md and worked-evaluation.json (read by
run_demo.py) and exits with code 1 if an error is missed or the clean records are rejected."""
import glob, json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD

HERE = os.path.dirname(os.path.abspath(__file__))
R = Namespace("https://healtheconomics.wiki/ontologies/rheo/RHEO_")
P = Namespace("http://purl.obolibrary.org/obo/rheo/profile#")   # application profile (audit round 2 fix, F5)
OBO_ = Namespace("http://purl.obolibrary.org/obo/")
DCT = Namespace("http://purl.org/dc/terms/")
EX = Namespace("https://healtheconomics.wiki/ontologies/rheo/example/")
SH = Namespace("http://www.w3.org/ns/shacl#")
ONT = ["rheo.ttl", "rheo-rni.ttl", "rheo-uncertainty.ttl"]
SHAPES = ["rheo-shapes.ttl", "rheo-rni-shapes.ttl", "rheo-uncertainty-shapes.ttl"]
DATA = ["examples/rheo-example-u017.ttl", "examples/rheo-example-uncertainty.ttl", "examples/scenarios/shared.ttl",
        "examples/scenarios/s01-appraisal-and-decision.ttl", "examples/scenarios/s06-vaccination.ttl", "examples/scenarios/s08-cohort-to-model.ttl"]

def load(files):
    g = Graph()
    for f in files: g.parse(os.path.join(HERE, f), format="turtle")
    return g
def short(v): return "" if v is None else str(v).rsplit("/", 1)[-1].replace("RHEO_", "")

# ------------------------------------------------------------------ planted errors
def _set(g, s, p, o): g.remove((s, p, None)); g.add((s, p, o))
def _set_part(g, s, stato, o):
    """Replace the value of the STATO-typed part of s (audit round 2 fix, F5)."""
    for p_ in list(g.objects(s, OBO_.BFO_0000051)):
        if (p_, RDF.type, stato) in g:
            for v_ in list(g.objects(p_, OBO_.OBI_0001938)): g.remove((v_, OBO_.OBI_0001937, None)); g.add((v_, OBO_.OBI_0001937, o))
ERRORS = [
 ("E01", "Two bases on one assignment", "A012 also adopts assumption AS002 besides selecting U017.",
  lambda g: g.add((EX.A012, R["1000011"], EX.AS002)), [("record rules", "exactly one estimate or adopt"), ("OWL reasoning", "isjoint")]),
 ("E02", "Model version of an assignment does not match the run", "Run RUN002 (version 2.0) also uses A021, which belongs to version 3.0.",
  lambda g: g.add((EX.RUN002, R["1000018"], EX.A021)), [("record rules", "belongs to a different model version")]),
 ("E03", "Missing units", "The unit of U017 is deleted.",
  lambda g: g.remove((EX.U017, P.unitLabel, None)), [("record rules", "needs its unit or scale"), ("record rules", "has no unit or scale")]),
 ("E04", "Unlabelled analysis", "The analysis label of A014 is deleted (it is not read as the base case).",
  lambda g: g.remove((EX.A014, P.analysisLabel, None)), [("record rules", "must state the analysis"), ("record rules", "not labelled for the run's analysis")]),
 ("E05", "Approved without a reviewer", "U017 stays 'approved' but its reviewer is deleted.",
  lambda g: g.remove((EX.U017, R["1000099"], None)), [("record rules", "approved record needs its reviewer")]),
 ("E06", "Observation after recording", "K03's 2025 observation is recorded on 10 January, before the 15 January visit it records.",
  lambda g: _set(g, EX.OBS_K03b, P.recordingTime, Literal("2025-01-10T09:00:00Z", datatype=XSD.dateTime)), [("record rules", "Observation after recording")]),
 ("E07", "Cross-version classification change claimed as innovation", "The statement that the vaccine programme opened 'vaccinated' is deleted, and C02's move into 'vaccinated' (a state added by version 2 of the classification) is asserted as an innovation.",
  lambda g: (g.remove((EX.VPROG, R["1000122"], None)), g.remove((EX.VPROG, P.effectiveDate, None)), g.add((EX.TR_C02_2, RDF.type, R["0000070"]))),
  [("RNI module rules", "needs a record that the later state was opened"), ("RNI rule", "TR_C02_2 -> 0000131")]),
 ("E08", "Missing population context", "The population that PR002 applies to is deleted.",
  lambda g: g.remove((EX.PR002, R["1000001"], None)), [("record rules", "must say which population"), ("record rules", "Missing population context")]),
 ("E09", "Missing time interval", "The time interval of PR002 is deleted.",
  lambda g: g.remove((EX.PR002, P.timeInterval, None)), [("record rules", "needs its time interval"), ("record rules", "Missing time interval")]),
 ("E10", "Incomplete justification (placeholder)", "The reason given by A013 is replaced by 'TBC'.",
  lambda g: _set(g, EX.A013, P.rationale, Literal("TBC")), [("record rules", "placeholder")]),
 ("E11", "Incomplete justification ('unchanged' when it changed)", "A022 (version 3.0) says 'Unchanged.' although version 2.0 used U020 and version 3.0 uses U021.",
  lambda g: _set(g, EX.A022, P.rationale, Literal("Unchanged.")), [("record rules", "previous model version assigned")]),
 ("E12", "Perspective given only as text", "The perspective specification of C004 is deleted; its text label remains.",
  lambda g: g.remove((EX.C004, R["1000049"], None)), [("record rules", "only as text")]),
 ("E13", "Instrument and value set run together", "U017's instrument, version and value set are replaced by one text, 'EQ-5D-3L, UK value set'.",
  lambda g: (g.remove((EX.U017, P.instrument, None)), g.remove((EX.U017, P.instrumentVersion, None)), _set(g, EX.U017, P.valueSet, Literal("EQ-5D-3L, UK value set"))),
  [("record rules", "names an instrument")]),
 ("E14", "Absorption stated on a state description", "'Dead' is marked 'is absorbing' on its state description, as in 0.2.2.",
  lambda g: g.add((EX.MDS_dead, R["2000068"], Literal(True))), [("record rules", "is obsolete")]),
 ("E15", "A date that does not exist", "The release date of version 2.0 becomes 30 February 2026.",
  lambda g: _set(g, EX.V002, DCT.issued, Literal("2026-02-30", datatype=XSD.date)), [("record rules", "Not a valid date")]),
 ("E16", "Correlation outside its range", "The imposed correlation between the two utilities becomes 1.4.",
  lambda g: _set_part(g, EX.CORR_U, OBO_.STATO_0000142, Literal("1.4", datatype=XSD.decimal)), [("uncertainty module rules", "between -1 and 1")]),
 ("E17", "An assumption used as an estimate", "A017 'selects' assumption AS001 as if it were an estimate, instead of adopting it.",
  lambda g: (g.remove((EX.A017, R["1000011"], None)), g.add((EX.A017, R["1000010"], EX.AS001))),
  [("record rules", "must point to an estimate"), ("OWL reasoning", "isjoint")]),
 ("E18", "A transition out of an absorbing state", "K07, recorded dead in January 2026, is recorded in stable disease in June 2026.",
  lambda g: (g.add((EX.OBS_K07d, RDF.type, R["0000066"])), g.add((EX.OBS_K07d, R["1000040"], EX.K07)), g.add((EX.OBS_K07d, P.observationDate, Literal("2026-06-01", datatype=XSD.date))),
             g.add((EX.OBS_K07d, R["1000042"], EX.MDS_stable)), g.add((EX.OBS_K07d, R["1000043"], EX.MD_v2)),
             g.add((EX.TR_K07_3, RDF.type, R["0000067"])), g.add((EX.TR_K07_3, R["1000045"], EX.OBS_K07c)), g.add((EX.TR_K07_3, R["1000046"], EX.OBS_K07d))),
  [("record rules", "treats as absorbing")]),
]

def run_checks(err_id):
    """Runs every check on the records with one planted error (or none, for 'CLEAN'). Returns the findings."""
    import pyshacl, owlrl
    ont, data = load(ONT), load(DATA)
    for _f in sorted(glob.glob(os.path.join(HERE, "imports", "*_import.owl"))): ont.parse(_f, format="xml")
    shapes = {"record rules": load(SHAPES[:1]), "RNI module rules": load(SHAPES[1:2]), "uncertainty module rules": load(SHAPES[2:])}
    spec = next((e for e in ERRORS if e[0] == err_id), None)
    if spec: spec[3](data)
    out = {"id": err_id, "findings": []}
    allshapes = Graph()
    for gsh in shapes.values(): allshapes += gsh
    origin = {}
    for name, gsh in shapes.items():
        for s in gsh.subjects(RDF.type, SH.NodeShape): origin[s] = name
    conf, rg, _ = pyshacl.validate(data, shacl_graph=allshapes, ont_graph=ont, inference="none", advanced=True, allow_warnings=True)
    top = set(rg.objects(None, SH.result)) - set(rg.objects(None, SH.detail))
    for r in top:
        if rg.value(r, SH.resultSeverity) != SH.Violation: continue
        src = rg.value(r, SH.sourceShape)
        owner = origin.get(src)
        if owner is None:   # a property shape: find the node shape that holds it
            owner = next((origin[n] for n in allshapes.subjects(SH.property, src) if n in origin), "record rules")
        out["findings"].append({"check": owner, "node": short(rg.value(r, SH.focusNode)), "message": str(rg.value(r, SH.resultMessage))})
    if spec is None or any(c == "OWL reasoning" for c, _ in spec[4]):
        g = ont + data
        c = owlrl.OWLRL_Semantics(g, axioms=False, daxioms=False, rdfs=False); c.closure()
        for m in c.error_messages[:3]:
            out["findings"].append({"check": "OWL reasoning", "node": "", "message": m[:220]})
    if spec is None or any(c == "RNI rule" for c, _ in spec[4]):
        inferred = (ont + data).query(open(os.path.join(HERE, "cq", "rni-rules.rq"), encoding="utf-8").read()).graph
        for t in sorted(set(inferred.subjects(RDF.type, R["0000131"]))):
            out["findings"].append({"check": "RNI rule", "node": short(t), "message": f"{short(t)} -> 0000131 ({inferred.value(t, P.rniExclusionReason)})"})
    return out

# ------------------------------------------------------------------ part 1: the trace
def trace(lines):
    g = load(ONT + DATA)
    for _f in sorted(glob.glob(os.path.join(HERE, "imports", "*_import.owl"))): g.parse(_f, format="xml")
    lab = lambda u: str(g.value(u, RDFS.label) or short(u))
    PF = {"2000002": P.unitLabel, "2000003": P.currencyCode, "2000004": P.priceYear, "2000020": P.analysisLabel, "2000018": DCT.issued,
          "2000006": P.timeInterval, "2000016": P.rationale, "2000008": P.sourceLocation, "2000019": DCT.issued, "2000037": P.recordStatus,
          "2000073": P.reviewDate, "2000074": P.approvalScope, "2000050": P.decision, "2000040": P.observationDate}
    def val(u, p):
        if p == "2000001":   # the data item's own value, through its OBI value specification
            return next((g.value(v_, OBO_.OBI_0001937) for v_ in g.objects(u, OBO_.OBI_0001938)), None)
        if p == "2000010":   # the standard error part
            return next((g.value(v_, OBO_.OBI_0001937) for p_ in g.objects(u, OBO_.BFO_0000051) if (p_, RDF.type, OBO_.STATO_0000562) in g for v_ in g.objects(p_, OBO_.OBI_0001938)), None)
        if p == "2000014":   # the distribution family, the type of the part with no value specification
            return next((t_ for p_ in g.objects(u, OBO_.BFO_0000051) if g.value(p_, OBO_.OBI_0001938) is None for t_ in g.objects(p_, RDF.type)), None)
        return g.value(u, PF[p]) if p in PF else g.value(u, R[p])
    res = EX.R005; run = val(res, "1000019"); mv = val(run, "1000017")
    lines += ["## Part 1. One result traced back to its evidence", "",
              f"**{lab(res)}**: {val(res, '2000001')} {val(res, '2000002')} ({val(res, '2000003')}, {val(res, '2000004')} prices).", "",
              f"- Produced by run **{short(run)}** ({lab(run)}), analysis \"{val(run, '2000020')}\", which executes **{short(mv)}** ({lab(mv)}, released {val(mv, '2000018')}).",
              f"- The run uses {len(set(g.objects(run, R['1000018'])))} parameter assignments, each stating its analysis, model version, basis and reason:", ""]
    lines += ["| Assignment | Parameter | Analyses | Basis | Kind | Unit | Population | Interval | Reason |", "|---|---|---|---|---|---|---|---|---|"]
    bases = []
    for a in sorted(g.objects(run, R["1000018"])):
        b = val(a, "1000010") or val(a, "1000011"); kind = "estimate" if val(a, "1000010") else "assumption"; bases.append(b)
        an = ", ".join(sorted(str(x) for x in g.objects(a, P.analysisLabel)))
        lines.append(f"| {short(a)} | {lab(val(a, '1000012'))} | {an} | {short(b)} | {kind} | {val(b, '2000002') or ''} | {short(val(b, '1000001'))} | "
                     f"{val(b, '2000006') or ''} | {val(a, '2000016')} |")
    lines += ["", "Behind each basis (derivation, source, notices, uncertainty and review):", ""]
    def chain(b, depth=0):
        pad = "  " * depth
        src = val(b, "1000025"); unc = val(b, "1000006")
        bits = []
        if src is not None:
            bits.append(f"from **{lab(src)}**" + (f", {val(b, '2000008')}" if val(b, "2000008") else ""))
            for n in g.subjects(R["1000008"], src): bits.append(f"source corrected by {short(n)} on {val(n, '2000019')}")
            for n in g.subjects(R["1000009"], src): bits.append(f"source RETRACTED by {short(n)} on {val(n, '2000019')}")
            for inv in g.objects(src, R["1000007"]):
                for other in g.subjects(R["1000007"], inv):
                    if other != src:
                        for n in g.subjects(R["1000008"], other): bits.append(f"another report of the same trial ({lab(other)}) corrected on {val(n, '2000019')}")
        if (b, RDF.type, R["0000020"]) in g: bits.append(f"assumption, justified: \"{val(b, '2000016')}\"")
        if unc is not None:
            ps = sorted((str(g.value(p, P.parameterName)), str(val(p, "2000001"))) for p in g.objects(unc, R["1000111"]))
            u = [f"SE {val(unc, '2000010')}" if val(unc, "2000010") is not None else "",
                 ("distribution " + short(val(unc, "2000014")) + " " + ", ".join(f"{k} = {v}" for k, v in ps)) if ps else "",
                 "drawn in " + short(val(unc, "1000114")) if val(unc, "1000114") else ""]
            bits.append("uncertainty: " + "; ".join(x for x in u if x))
        else:
            bits.append("no uncertainty recorded")
        if val(b, "2000037"): bits.append(f"status {val(b, '2000037')} by {lab(val(b, '1000099'))} on {val(b, '2000073')} for \"{val(b, '2000074')}\"")
        lines.append(f"{pad}- **{short(b)}** ({lab(b)}), value {val(b, '2000001')}: " + "; ".join(bits))
        for d in sorted(g.objects(b, R["1000026"])): chain(d, depth + 1)
    for b in bases: chain(b)
    lines += ["", f"- The recommendation that relied on R005: " + ", ".join(f"{short(r)} ({val(r, '2000050')}, {val(r, '2000040')})" for r in g.subjects(R["1000061"], res)), ""]

def main():
    t0 = time.time()
    ids = ["CLEAN"] + [e[0] for e in ERRORS]
    with ProcessPoolExecutor(max_workers=min(len(ids), os.cpu_count() or 4)) as pool:
        results = {r["id"]: r for r in pool.map(run_checks, ids)}
    clean = results["CLEAN"]
    lines = ["# RHEO 0.5.1 worked evaluation", "", "All data fictional. Written by `worked_evaluation.py`; checks run on the u017 example, the uncertainty example and scenarios S1, S6 and S8.", ""]
    trace(lines)
    lines += ["## Part 2. Errors planted one at a time, and the checks that catch them", "",
              f"Clean records first: {len(clean['findings'])} violations, contradictions or unclassified transitions "
              "(the record rules, the module rules, OWL 2 RL reasoning and the RNI rule all accept them).", "",
              "| # | Error planted | What was changed | Expected check | Caught | Message |", "|---|---|---|---|---|---|"]
    summary, ok_all = [], not clean["findings"]
    for eid, name, what, _, expected in ERRORS:
        found = results[eid]["findings"]
        for check, words in expected:
            hit = next((f for f in found if f["check"] == check and words in f["message"]), None)
            ok_all &= hit is not None
            summary.append({"id": eid, "error": name, "check": check, "expected": words, "caught": hit is not None, "message": hit["message"] if hit else ""})
            lines.append(f"| {eid} | {name} | {what} | {check} | {'yes' if hit else 'NO'} | {(hit['message'] if hit else '').replace('|', '/')[:200]} |")
        others = sorted({f["message"][:120] for f in found if not any(f["check"] == c and w in f["message"] for c, w in expected)})
        if others:
            summary.append({"id": eid, "error": name, "check": "also reported", "expected": "", "caught": True, "message": " / ".join(others)})
    lines += ["", "Other findings reported for the same planted errors (secondary effects of the same change):", ""]
    lines += [f"- {s['id']}: {s['message']}" for s in summary if s["check"] == "also reported"]
    lines += ["", "What the reasoner can and cannot do here: OWL 2 RL finds E01 and E17 because estimates and assumptions are disjoint and an assignment "
              "has at most one basis. Under open-world semantics a missing unit, analysis or reviewer is not a contradiction, and two estimates as two "
              "bases would be read as the same thing, so those errors are caught by the record rules, not by reasoning.", "",
              f"OVERALL: {'EVERY PLANTED ERROR CAUGHT' if ok_all else 'SOME PLANTED ERRORS MISSED'} ({time.time() - t0:.0f} s)"]
    open(os.path.join(HERE, "worked-evaluation-report.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    json.dump({"clean_findings": clean["findings"], "results": summary, "all_caught": ok_all}, open(os.path.join(HERE, "worked-evaluation.json"), "w", encoding="utf-8"), indent=1)
    print("\n".join(lines[-1:]))
    return 0 if ok_all else 1

if __name__ == "__main__":
    sys.exit(main())
