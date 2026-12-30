# -*- coding: utf-8 -*-
"""RHEO 0.5.1 demonstration (first written for v0.3.0): one command, no set-up beyond `pip install -r requirements.txt`.

    python run_demo.py

It reads the release files at the root of the repository (rheo.owl, rheo-rni.owl), the application profile in profile/ and the
mapping set in mappings/, so it tests what is published. No copies of them are kept here. It runs the checks below, prints a report, saves it as demo-report.md (overwriting the previous run) and exits with code
1 if any check fails. All example data is fictional (invented people, organizations, prices and counts; the low- and
middle-income scenario uses the ISO user-assigned country code XA and the ISO test currency code XTS).
  1. Terms      every RHEO term (core, RNI module, uncertainty module) has a label, a definition and a definition source;
                no live data property or datatype (record fields are in the application profile since the audit round 2 fix)
  1b. Modules   the edit file names no RNI or uncertainty term and rheo.owl names no RNI term; rheo.owl alone accepts the examples
  2. Meaning    OWL 2 RL reasoning finds no contradiction in the examples and finds the three planted contradictions
  3. Records    the record rules (core, RNI module, uncertainty module) accept the examples and the legitimate edge cases,
                and reject each planted bad record with the expected message, without rejecting any valid record
  4. RNI        the RNI rule (RNI module) classifies every observed transition, or leaves it unclassified with a reason
  4b. QALYs     recorded QALYs (undiscounted and discounted) are recalculated in Python from the utility records
  4c. Uncertainty  structured distribution parameters (authoritative) agree with their text copies
  4d. Model results  every stored result of the worked model equals its recomputation from the records (src/u017_model.py)
  5. Questions  forty-one competency questions return exactly the expected answers (numbers compared as numbers)
  6-8. Traces   the briefing's question; a result traced to its evidence; a result traced down to the persons behind it
  9. Hooks      the operational readings of 'requires' and 'is confidential' (ops/*.rq) are tested
  10. Worked evaluation  worked_evaluation.py traces one result and plants eighteen errors; each must be caught"""
import csv, json, os, sys, glob, re, subprocess
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDFS, OWL, RDF, XSD
import pyshacl, owlrl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # the repository root, where the release files are
R = Namespace("http://purl.obolibrary.org/obo/RHEO_")
OBO = Namespace("http://purl.obolibrary.org/obo/")
SH = Namespace("http://www.w3.org/ns/shacl#")
# Since the audit round 2 fix (22 November 2026, item F5) record fields are in the RHEO application profile (profile/):
# a data item's own value is the number of its OBI value specification, a standard error or correlation coefficient is the
# number of a STATO-typed part, and the other fields are profile properties (P).
P = Namespace("http://purl.obolibrary.org/obo/rheo/profile#")
def num(g, x):
    """The data item's own value: x obo:OBI_0001938 [ obo:OBI_0001937 value ]."""
    for vs_ in g.objects(x, OBO.OBI_0001938):
        v_ = g.value(vs_, OBO.OBI_0001937)
        if v_ is not None: return v_
    return None
def partval(g, x, stato):
    """The value of the part of x typed with the STATO class (standard error, correlation coefficient, covariance)."""
    for p_ in g.objects(x, OBO.BFO_0000051):
        if (p_, RDF.type, stato) in g: return num(g, p_)
    return None
ok_all, lines = True, ["# RHEO 0.5.1 demonstration report", "", "All example data is fictional.", ""]
def say(s=""): print(s); lines.append(s)
def check(name, passed, detail=""):
    global ok_all
    ok_all &= bool(passed)
    say(f"- [{'PASS' if passed else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
def load(*files):
    g = Graph()
    for f in files: g.parse(os.path.join(HERE, f), format="xml" if f.endswith(".owl") else "turtle")
    return g
def short(v): return "" if v is None else str(v).rsplit("/", 1)[-1].replace("RHEO_", "")
def norm(s):
    """Compare numbers as numbers: '4210.0', '4210' and '4.21E3' are the same answer."""
    try:
        x = float(s)
        return ("%.6f" % x).rstrip("0").rstrip(".") if re.fullmatch(r"[-+0-9.eE]+", s) else s
    except (TypeError, ValueError):
        return s

# The release files. rheo.owl holds the core, the uncertainty component and the import modules; rheo-rni.owl adds the RNI classes.
core = load("../rheo.owl"); rni = load("../rheo-rni.owl")
ont = core + rni
core_shapes = load("../profile/rheo-profile.ttl")
shapes = load("../profile/rheo-profile.ttl", "../profile/rheo-rni-profile.ttl", "../profile/rheo-uncertainty-profile.ttl")
# The release merges the import modules and the uncertainty component into rheo.owl. Which reused classes RHEO names itself, and
# which terms belong to the component, is read from the source files that the release is built from.
def source_text(name): return open(os.path.join(ROOT, "src", "ontology", name), encoding="utf-8").read()
EDIT_TXT, UNC_TXT = source_text("rheo-edit.owl"), source_text("components/rheo-uncertainty.owl")
SCEN = sorted(os.path.relpath(f, HERE) for f in glob.glob(os.path.join(HERE, "examples", "scenarios", "*.ttl")))
EX = ["examples/rheo-example-u017.ttl", "examples/rheo-example-uncertainty.ttl"] + SCEN
EDGE, BAD = "examples/rheo-example-edge-cases-valid.ttl", "examples/rheo-example-invalid.ttl"
NSCEN = len(SCEN) - 1   # shared.ttl is not a scenario

say("## 1. Terms")
terms = {s for s in ont.subjects() if str(s).startswith(str(R))}
miss = [short(t) for t in terms if not (ont.value(t, RDFS.label) and ont.value(t, OBO.IAO_0000115) and (ont.value(t, OBO.IAO_0000119) or str(ont.value(t, OWL.deprecated)).lower() == 'true'))]
check(f"{len(terms)} RHEO terms (core and both modules) have a label and a definition, and every live term a definition source", not miss, ", ".join(miss))
NAMED = set(re.findall(r"\bobo:([A-Za-z]+_\d+)\b", EDIT_TXT + UNC_TXT)) | {str(x).rsplit("/", 1)[-1] for tr in rni for x in tr}
classes = {c for c in ont.subjects(RDF.type, OWL.Class) if str(c).startswith(str(OBO)) and str(c)[len(str(OBO)):] in NAMED}
nodef = [short(c) for c in classes if not (ont.value(c, OBO.IAO_0000115) or ont.value(c, URIRef("http://www.w3.org/2004/02/skos/core#definition")))]
NO_SOURCE_DEFINITION = {   # imported classes RHEO uses whose own pinned source release has no textual definition
    "NCBITaxon_9606": "Homo sapiens; NCBITaxon taxslim 2026-11-09 gives no taxon a textual definition; used in the agent ranges and record rules",
    "COB_0000035": "completely executed planned process; COB 2025-12-15 gives it a label, parents and a disjointness axiom only; parent of RHEO_0000031 model run",
    "OMRSE_00000095": "payer role; OMRSE 2026-09-03 gives it a label and a parent only; parent of RHEO_0000040 health care payer role, whose editor note says so"}
exempt = sorted(x_ for x_ in nodef if x_ in NO_SOURCE_DEFINITION); nodef = sorted(x_ for x_ in nodef if x_ not in NO_SOURCE_DEFINITION)
stale = sorted(x_ for x_ in NO_SOURCE_DEFINITION if x_ not in exempt)
check(f"All {len(classes)} classes, including the reused ones, have a definition, apart from {len(exempt)} documented exemptions (imported classes whose own source gives none)", not nodef and not stale,
      "; ".join(["no definition: " + ", ".join(nodef)] * bool(nodef) + ["exemption no longer needed: " + ", ".join(stale)] * bool(stale)
                + ["exempt: " + ", ".join(f"{x_} ({NO_SOURCE_DEFINITION[x_]})" for x_ in exempt)] * bool(exempt)))
# audit round 2 fix (F5): record fields moved to the application profile, so no data property or datatype is left. The former ones,
# and the other terms retired before the first OBO release (issue 4), are only in iri-map.tsv, which says what to use instead
IRI_MAP = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), "iri-map.tsv"), encoding="utf-8"), delimiter="\t"))
RETIRED = {r_["rheo_id"][5:]: r_ for r_ in IRI_MAP if r_["status"] == "retired"}
dprops = {s for g_ in (core, rni) for s in g_.subjects(RDF.type, OWL.DatatypeProperty) if str(s).startswith(str(R))}
dtypes = {s for g_ in (core, rni) for s in g_.subjects(RDF.type, RDFS.Datatype) if str(s).startswith(str(R))}
check("No RHEO data property or datatype is left", not dprops and not dtypes, ", ".join(sorted(short(s) for s in dprops | dtypes)))
back = sorted(short(t_) for t_ in terms if short(t_) in RETIRED)
unlisted = sorted({short(t_) for t_ in terms} ^ {r_["rheo_id"][5:] for r_ in IRI_MAP if r_["status"] == "live"})
no_advice = sorted(k_ for k_, r_ in RETIRED.items() if not (r_["replaced_by"] or r_["consider"] or r_["note"]))
check(f"None of the {len(RETIRED)} retired terms is in the ontology, iri-map.tsv lists exactly the terms that are, and it says for each retired term what to use instead or why there is nothing",
      not back and not unlisted and not no_advice, "; ".join(["back: " + ", ".join(back)] * bool(back) + ["not as listed: " + ", ".join(unlisted)] * bool(unlisted) + ["no advice: " + ", ".join(no_advice)] * bool(no_advice)))
dt_defs = [short(s) for s in dtypes if core.value(s, OWL.equivalentClass) is not None]
check("No RHEO datatype keeps a datatype definition (the profile uses xsd:date, xsd:duration and xsd:gYear)", not dt_defs, ", ".join(dt_defs))

say(""); say("## 1b. Modules (the core does not depend on them)")
# all terms are defined by rheo.owl, so the terms of the two modules are told apart by the file that defines them
RNI_IRI = URIRef("http://purl.obolibrary.org/obo/rheo/rheo-rni.owl")
def defined_in(txt): return {R[i_] for i_ in re.findall(r"^AnnotationAssertion\(rdfs:isDefinedBy obo:RHEO_(\d{7}) ", txt, re.M)}
edit_terms = defined_in(EDIT_TXT)   # a module file also repeats the annotations of a few core terms it uses
rniterms = {s for s in rni.subjects(RDFS.isDefinedBy, None) if str(s).startswith(str(R))} - edit_terms
uncterms = defined_in(UNC_TXT) - edit_terms
modterms = rniterms | uncterms
refs = sorted({i_ for i_ in re.findall(r"obo:RHEO_(\d{7})", EDIT_TXT) if R[i_] in modterms} | {short(x) for tr in core for x in tr if x in rniterms})
check(f"The core (rheo-edit.owl) mentions none of the {len(modterms)} module terms, and rheo.owl none of the {len(rniterms)} RNI terms",
      bool(rniterms) and bool(uncterms) and not refs, ", ".join(refs))
srefs = sorted({short(x) for tr in core_shapes for x in tr if x in modterms} | {t for t in re.findall(r"rheo:(\d{7})", open(os.path.join(ROOT, "profile", "rheo-profile.ttl"), encoding="utf-8").read()) if R[t] in modterms})
# Adapted in the audit round 2 fix (Builder D, 22 November 2026), after curator decision 4 (F5, record rules moved to the
# application profile with OBO PURLs). The 0.5.0 rule "a distribution needs its parameters" accepted the uncertainty
# module's structured parameters by testing rdfs:isDefinedBy of the property; in the released ontology every term,
# including those of the uncertainty component merged into rheo.owl, is defined by rheo.owl, so the profile names the two
# relations instead (has distribution parameter RHEO_1000111, drawn in draw set RHEO_1000114). Only those two uncertainty
# terms are allowed, and only in that rule; any other module term, and any RNI term at all, still fails the check.
_core_shapes_txt = open(os.path.join(ROOT, "profile", "rheo-profile.ttl"), encoding="utf-8").read()
_allowed_unc = {"1000111", "1000114"}
_in_rule = ("FILTER NOT EXISTS { $this rheo:1000111|rheo:1000114 ?x }" in _core_shapes_txt
            and _core_shapes_txt.count("rheo:1000111") == 1 and _core_shapes_txt.count("rheo:1000114") == 1)
srefs_bad = [t for t in srefs if t not in _allowed_unc or not _in_rule]
check("The core record rules mention no module term, apart from the two uncertainty relations that the distribution rule accepts in place of the parameter text (adapted after curator decision 4, F5)",
      not srefs_bad, ", ".join(srefs_bad) if srefs_bad else "allowed in the distribution rule only: " + ", ".join(srefs))
UNC_COMP = "http://purl.obolibrary.org/obo/rheo/components/rheo-uncertainty.owl"
def source_imports(txt): return re.findall(r"^Import\(<([^>]+)>\)", txt, re.M)
MAIN_REL = URIRef("http://purl.obolibrary.org/obo/rheo/releases/2026-11-21/rheo.owl")
check("ODK layout since audit round 2 (F15): the edit file imports the uncertainty component and no RNI file, the RNI product imports the main release by its 2026-11-21 version IRI, and the uncertainty component imports no RHEO file",
      UNC_COMP in source_imports(EDIT_TXT) and not [o for o in source_imports(EDIT_TXT) if "rni" in o]
      and (RNI_IRI, OWL.imports, MAIN_REL) in rni
      and not [o for o in source_imports(UNC_TXT) if "rheo" in o and "/imports/" not in o])
xsd_date_lits = [str(s) for g_ in (core, rni) for s, p_, o in g_ if isinstance(o, Literal) and o.datatype == XSD.date and p_ not in (URIRef("http://purl.org/dc/terms/issued"), URIRef("http://purl.org/dc/terms/modified"), URIRef("http://purl.org/dc/terms/created"))]
check("No literal in the ontology files uses xsd:date, which is outside the OWL 2 datatype map", not xsd_date_lits, ", ".join(xsd_date_lits[:3]))
check("The RNI module is labelled as the reading adopted for this version, kept apart from the core",
      "adopted reading" in " ".join(str(x) for x in rni.objects(RNI_IRI, RDFS.comment)).lower())
def rl_errors(g):
    c = owlrl.OWLRL_Semantics(g, axioms=False, daxioms=False, rdfs=False); c.closure(); return c.error_messages
e = rl_errors(core + load(*EX))
check("rheo.owl alone (without the RNI product): reasoning over the examples finds no contradiction", not e, "; ".join(m[:120] for m in e[:3]))
def validate(data, shp=None, o=None):
    conforms, rg, _ = pyshacl.validate(data, shacl_graph=shp if shp is not None else shapes, ont_graph=o if o is not None else ont,
                                       inference="none", advanced=True, allow_warnings=True)
    top = set(rg.objects(None, SH.result)) - set(rg.objects(None, SH.detail))      # top-level results only, not nested details
    return conforms, [(short(rg.value(r, SH.focusNode)), short(rg.value(r, SH.resultSeverity)), str(rg.value(r, SH.resultMessage)))
                      for r in top]
conf, res = validate(load(*EX), core_shapes, core)
viol = [r for r in res if r[1] == "shacl#Violation"]
check("rheo.owl alone (without the RNI product): the core record rules accept the worked example and every scenario", not viol, "; ".join(f"{a}: {m}" for a, _, m in viol[:4]))

say(""); say("## 2. Meaning (OWL 2 RL reasoning)")
e = rl_errors(ont + load(*EX, EDGE))
check(f"Ontology with both modules, worked example, uncertainty example, {NSCEN} scenarios and edge cases: no contradictions", not e, "; ".join(m[:120] for m in e[:3]))
for f, what, word in [("examples/rheo-example-inconsistent.ttl", "an assumption used as an estimate", "isjoint"),
                      ("examples/rheo-example-inconsistent-2.ttl", "two versions each the previous version of the other", "symmetric"),
                      ("examples/rheo-example-inconsistent-3.ttl", "one assignment with an estimate and an assumption as its two bases (at most one basis)", "isjoint")]:
    e = rl_errors(ont + load(*EX, f))
    check(f"Planted contradiction detected: {what}", any(word in m for m in e), (e[0][:150] + "...") if e else "not detected")

say(""); say("## 3. Records (SHACL: core rules and module rules)")
conf, res = validate(load(*EX))
viol = [r for r in res if r[1] == "shacl#Violation"]
check(f"Worked example, uncertainty example and {NSCEN} scenarios pass every record rule", conf and not viol, "; ".join(f"{a}: {m}" for a, _, m in viol[:6]))
for a, _, m in [r for r in res if r[1] == "shacl#Warning"]: say(f"  - warning on {a}: {m}")
conf, res = validate(load(*EX, EDGE))
viol = [r for r in res if r[1] == "shacl#Violation"]
n_ok = len([l for l in open(os.path.join(HERE, EDGE), encoding="utf-8") if l.startswith("ex:OK")])
check(f"{n_ok} legitimate edge cases pass", not viol, "; ".join(f"{a}: {m}" for a, _, m in viol[:6]))
conf, res = validate(load(*EX, BAD))
expect = {"BAD01": "which population it applies to", "BAD02": "cannot exceed 1", "BAD03": "price year",
          "BAD04": "exactly one estimate or adopt", "BAD05": "outside its own uncertainty interval",
          "BAD06": "different model version", "BAD07": "time interval", "BAD09": "must be a population specification",
          "BAD10": "must name the document", "BAD11": "exactly one numeric value", "BAD12": "not one of the model version",
          "BAD13": "currency differs", "BAD14": "must list the parameter assignments", "BAD15": "proportion",
          "BAD16": "cannot be negative", "BAD17": "no chain", "BAD18": "own previous versions",
          "BAD19": "monetary unit needs its currency", "BAD20": "must be a STATO distribution",
          "BAD21": "does not set every parameter", "BAD22": "missingness reason",
          "BAD30": "quantity used multiplied by the unit cost", "BAD31": "not counted in this perspective",
          "BAD32": "do not balance", "BAD33": "not part of the classification scheme", "BAD34": "same person or entity",
          "BAD35": "dated after the earlier one", "BAD37": "contradicts its observations",
          "BAD38": "records a net price", "BAD39": "must state its decision", "BAD40": "different kind of resource",
          "BAD41": "different classification schemes", "BAD42": "treats as absorbing", "BAD43": "not consecutive", "BAD44": "mutually exclusive",
          "BAD46": "not marked confidential", "BAD47": "who paid", "BAD48": "different perspective from its own", "BAD49": "between 0 and 1",
          "BAD50": "two different currencies", "BAD51": "StockOrGroup", "BAD52": "projected counts", "BAD53": "needs its date",
          "BAD55": "do not correspond", "BAD55b": "do not correspond", "BAD56": "do not correspond", "BAD56b": "do not correspond",
          "BAD57": "for counts only",
          # 0.3.0
          "BAD60": "must state the analysis", "BAD61": "placeholder", "BAD62": "previous model version assigned", "BAD63": "has no unit or scale",
          "BAD64": "Missing population context", "BAD65": "Missing time interval", "BAD66": "not labelled for the run's analysis",
          "BAD67": "only as text", "BAD68": "names an instrument", "BAD69": "Not a valid date", "BAD70": "Observation after recording",
          "BAD71": "approved record needs its reviewer", "BAD72": "one of: draft", "BAD73": "is obsolete", "BAD74": "can only treat a state of that version",
          "BAD75": "forgone alternative", "BAD76": "not the sum", "BAD77": "needs the factor", "BAD78": "option's cost minus",
          "BAD79": "must show how its value was produced", "BAD80": "is not such a class", "BAD81": "must be new",
          "BAD82": "effective date", "BAD83": "concerns exactly one", "BAD84": "needs a record that the later state was opened",
          "BAD85": "linked state maintenance resource use", "BAD86": "between -1 and 1", "BAD87U": "do not match the distribution family",
          "BAD88": "at least two quantities", "BAD89": "greater than zero",
          # after reviews A and B
          "BAD91": "derived from a confidential estimate", "BAD92": "placeholder", "BAD93": "empty duration", "BAD94": "two assignments for the same parameter",
          "BAD95": "approved record needs its reviewer", "BAD96": "different currency, price year or perspective", "BAD97": "kind of resource is not an alternative use",
          "BAD98": "keeps the currency", "BAD99": "discounted and undiscounted", "BAD100": "text copy", "BAD101": "needs its distribution family",
          "BAD102": "must belong to one joint", "BAD103": "positive semi-definite", "BAD104": "neither draws", "BAD105": "unit code",
          "BAD106": "does not count", "BAD107": "ICER is not", "BAD108": "where or for whom", "BAD109": "one reviewer", "BAD110": "Only an institutional act records an opened state"}
for bad, words in expect.items():
    hit = [m for a, s, m in res if a == bad and s == "shacl#Violation" and words in m]
    check(f"{bad} rejected", bool(hit), hit[0] if hit else f"expected a violation mentioning '{words}'")
for w, words in {"WARN36": "differs from the tariff", "WARN54": "no flows are recorded", "WARN55": "straddles a count date",
                 "WARN57": "values a model state", "WARN58": "different methods"}.items():
    hit = [m for a, s, m in res if a == w and s == "shacl#Warning" and words in m]
    check(f"{w} flagged as a warning, not rejected", bool(hit) and not [m for a, s, m in res if a == w and s == "shacl#Violation"],
          hit[0] if hit else f"expected a warning mentioning '{words}'")
others = sorted({a for a, s, m in res if s == "shacl#Violation" and not a.startswith("BAD")})
check("No valid record is rejected when bad records are mixed in", not others, ", ".join(others))

say(""); say("## 4. RNI classification (RNI module: Replacement, Novation, Innovation)")
RNI_RULE = open(os.path.join(HERE, "cq", "rni-rules.rq"), encoding="utf-8").read()
data = ont + load(*EX)
inferred = data.query(RNI_RULE).graph
trs = set(data.subjects(RDF.type, R["0000067"]))
FOUR = {R["0000068"], R["0000069"], R["0000070"], R["0000131"]}
types = {t: set(inferred.objects(t, RDF.type)) & FOUR for t in trs}
check(f"Every one of {len(trs)} transitions gets exactly one result: replacement, novation, innovation or unclassified", all(len(v) == 1 for v in types.values()),
      ", ".join(short(t) for t, v in types.items() if len(v) != 1))
from collections import Counter
cnt = Counter(short(next(iter(v))) for v in types.values() if v)
say(f"  - replacement {cnt.get('0000068', 0)} (of which actively reproduced {len(set(inferred.subjects(RDF.type, R['0000133'])))}), "
    f"novation {cnt.get('0000069', 0)}, innovation {cnt.get('0000070', 0)}, unclassified {cnt.get('0000131', 0)}")
innov = [t for t, v in types.items() if R["0000070"] in v]
check("Every innovation rests on a recorded change in possibilities, not on a new category alone",
      all(data.query("PREFIX rheo: <http://purl.obolibrary.org/obo/RHEO_> ASK { ?t rheo:1000046/rheo:1000042 ?x . ?p rheo:1000122 ?x }", initBindings={"t": t}).askAnswer for t in innov),
      ", ".join(short(t) for t in innov))
e = rl_errors(ont + load(*EX) + inferred)
check("Reasoning over the classified transitions finds no contradiction", not e, "; ".join(m[:120] for m in e[:2]))
conf, res = validate(load(*EX) + inferred)
viol = [r for r in res if r[1] == "shacl#Violation"]
check("The record rules accept the classified transitions (the rule and the RNI module's record rules agree)", not viol, "; ".join(f"{a}: {m}" for a, _, m in viol[:3]))
EXN = Namespace("https://healtheconomics.wiki/ontologies/rheo/example/")
edge = ont + load(*EX, EDGE)
inf2 = edge.query(RNI_RULE).graph
want_rni = {"OK25": ["0000068"], "OK26": ["0000068"], "OK27": ["0000069"], "OK29": ["0000068"], "OK30": ["0000131"], "OK31": ["0000131"], "OK32": ["0000070"],
            "OK37": ["0000068"], "OK38": ["0000070"], "OK39": ["0000131"], "OK40": ["0000068", "0000133"]}
got_rni = {k: sorted(short(o) for o in inf2.objects(EXN[k], RDF.type)) for k in want_rni}
check("Edge cases: back over several versions and merged states (OK25 to OK27, OK29); a new category with no new possibility is left unclassified (OK30); "
      "a change in knowledge is left unclassified (OK31); a state already listed but opened between the observations is an innovation (OK32); "
      "a refinement of dead is not a move out of it (OK37); a local opening counts only in its area (OK38, OK39); maintenance whose period overlaps the interval counts (OK40)",
      all(got_rni[k] == v for k, v in want_rni.items()), str(got_rni))
why = {k: str(inf2.value(EXN[k], P.rniExclusionReason)) for k in ("OK30", "OK31", "OK39")}
check("Unclassified transitions carry the reason", why["OK30"].startswith("classification only") and why["OK31"].startswith("knowledge change")
      and why["OK39"].startswith("entered before the recorded opening"), str(why))
data += inferred   # the competency questions read the classified transitions (CQ14 and CQ40 check them against independently stated answers)

say(""); say("## 4b. QALYs and discounting (recomputed independently in Python)")
U = Namespace("https://healtheconomics.wiki/ontologies/rheo/example/")
ok_q = []
for person in ("K01", "K03", "K05"):
    pts = sorted((float(data.value(m, P.timePoint)), float(num(data, m)))
                 for m in data.subjects(RDF.type, R["0000090"]) if data.value(m, R["1000040"]) == U[person] and num(data, m) is not None)
    und = sum((a[1] + b[1]) / 2 * (b[0] - a[0]) for a, b in zip(pts, pts[1:]))
    dis = sum((a[1] + b[1]) / 2 * (b[0] - a[0]) / 1.035 ** int(a[0]) for a, b in zip(pts, pts[1:]))
    rec = {str(data.value(q, P.isDiscounted)).lower(): float(num(data, q)) for q in data.subjects(R["1000040"], U[person]) if (q, RDF.type, R["0000092"]) in data}
    ok_q.append(abs(rec.get("false", -1) - und) < 0.0005 and abs(rec.get("true", -1) - dis) < 0.0005)
    say(f"  - {person}: undiscounted {und:.4f} (recorded {rec.get('false')}), discounted at 3.5% {dis:.4f} (recorded {rec.get('true')})")
check("Recorded QALYs, undiscounted and discounted, match an independent calculation from the utility records", all(ok_q))


say(""); say("## 4c. Uncertainty extension: structured parameters are authoritative, the text is a copy")
bad_copy, n_struct = [], 0
for u in set(data.subjects(R["1000111"], None)):
    n_struct += 1
    txt = str(data.value(u, P.distributionParameterText) or "")
    parsed = {k.strip(): float(v) for k, v in (p.split("=") for p in txt.split(";") if "=" in p)}
    struct = {str(data.value(p, P.parameterName)): float(num(data, p)) for p in data.objects(u, R["1000111"])}
    if txt and (set(parsed) != set(struct) or any(abs(parsed[k] - struct[k]) > 1e-9 for k in struct)): bad_copy.append(short(u))
check(f"{n_struct} uncertainty specifications with structured parameters: each text copy agrees with them", n_struct and not bad_copy, ", ".join(bad_copy))
drawn = sorted(short(u) for u in data.subjects(R["1000114"], EXN.DRAWS_V002))
check("The draw set of the version 2.0 probabilistic analysis identifies the quantities sampled together", len(drawn) >= 2, ", ".join(drawn))

say(""); say("## 4d. The worked model's results are recomputed from its records (src/u017_model.py)")
sys.path.insert(0, os.path.join(HERE, "src")); import u017_model
for v_ in ("V002", "V003"):
    mv_ = EXN[v_]
    have = {k_: data.value(mv_, p_) for k_, p_ in (("time horizon", P.timeHorizon), ("cycle length", P.cycleLength), ("cost discount rate", P.costDiscountRate),
            ("outcome discount rate", P.outcomeDiscountRate), ("currency", P.currencyCode), ("price year", P.priceYear), ("perspective", R["1000049"]), ("structure and stopping rule", P.rationale))}
    check(f"Model version {v_} states its settings: " + ", ".join(f"{k_} {short(x_) if isinstance(x_, URIRef) else ('given' if k_ == 'structure and stopping rule' else x_)}" for k_, x_ in have.items()),
          all(x_ is not None for x_ in have.values()))
recomp = u017_model.compute(load(*u017_model.FILES))
covered = {r_ for run_ in ("RUN002", "RUN003", "RUN002P") for r_ in data.subjects(R["1000019"], EXN[run_])}
check("Every stored result of the worked model's runs is recomputed", covered == set(recomp), ", ".join(sorted(short(x_) for x_ in covered ^ set(recomp))))
for iri_, (v_, d_) in sorted(recomp.items(), key=lambda x_: str(x_[0])):
    st_ = float(num(data, iri_))
    check(f"{short(iri_)} ({data.value(iri_, P.measuredQuantity)}): stored {num(data, iri_)}, recomputed {v_}", abs(st_ - v_) <= 0.5 * 10 ** -d_ + 1e-9)

say(""); say("## 5. Competency questions")
exp = json.load(open(os.path.join(HERE, "cq", "expected.json"), encoding="utf-8"))
answers = {}
for f in sorted(glob.glob(os.path.join(HERE, "cq", "cq*.rq"))):
    key = os.path.basename(f)[:-3]; q = open(f, encoding="utf-8").read()
    question = q.splitlines()[0].lstrip("# ").strip()
    rows = list(data.query(q)); answers[key] = rows
    cols = exp[key]["columns"]
    got = sorted([[norm(short(r[c])) for c in cols] for r in rows]); want = sorted([[norm(x) for x in row] for row in exp[key]["rows"]])
    leaked = [x for x in exp[key]["must_not_include"] if x in {short(v) for r in rows for v in r}]
    check(question, got == want and not leaked, "" if got == want and not leaked else f"got {got}; leaked {leaked}")

say(""); say("## 5b. The questions stay correct when further valid records are added")
more = data + load("examples/cq-robustness-additions.ttl")
for key, spec in json.load(open(os.path.join(HERE, "cq", "expected-with-additions.json"), encoding="utf-8")).items():
    rows = list(more.query(open(os.path.join(HERE, "cq", key + ".rq"), encoding="utf-8").read())); cols = exp[key]["columns"]
    got = sorted([[norm(short(r[c])) for c in cols] for r in rows]); want = sorted([[norm(x) for x in row] for row in spec["rows"]])
    leaked = [x for x in spec.get("must_not_include", []) if x in {short(v) for r in rows for v in r}]
    check(f"{key[:4].upper()} with {spec['added']}", got == want and not leaked, "" if got == want and not leaked else f"got {got}; leaked {leaked}")

lab = lambda u: str(data.value(URIRef(u), RDFS.label) or short(u))
say(""); say("## 6. The briefing's question, answered")
for r in answers["cq01-corrected-or-retracted-sources"]:
    rep = f" A corrected value is available: {short(r['replacement'])}." if r["replacement"] else ""
    say(f"- {lab(r['version'])} uses {short(r['estimate'])} ({r['via']}). Source: {lab(r['source'])}, {r['notice_type']} "
        f"dated {r['notice_date']} ({r['timing']}). Affects the value used: {r['affects_value_used']}.{rep}")
for r in answers["cq22-decisions-at-risk"]:
    say(f"- Decision {short(r['recommendation'])} ({r['decision_date']}) rests on {short(r['estimate'])}, whose source had a {r['notice_type']} on {r['notice_date']}.")
say(""); say("## 7. A result traced to its evidence")
say(f"{lab('https://healtheconomics.wiki/ontologies/rheo/example/R005')} depends on:")
for r in answers["cq02-evidence-behind-a-result"]:
    if str(r["basis_type"]) == "assumption":
        tail = "a modelling assumption, no source"
    else:
        tail = (f"from {lab(r['source'])}" if r["evidence"] == r["basis"] else f"calculated from {short(r['evidence'])}, from {lab(r['source'])}")
    say(f"- {lab(r['parameter'])}: {short(r['basis'])} (assignment {short(r['assignment'])}), {tail}")
say(""); say("## 8. A result traced down to the people behind it")
people = [short(r["person"]) for r in answers["cq16-result-to-persons"]]
say(f"{lab('https://healtheconomics.wiki/ontologies/rheo/example/R201')} rests on PR010, calculated from the registry transitions of {len(people)} persons: {', '.join(people)}.")

say(""); say("## 9. Operational hooks (ops/)")
FR = open(os.path.join(HERE, "ops", "funding-rule.rq"), encoding="utf-8").read()
cq36 = sorted(short(r[0]) for r in data.query(open(os.path.join(HERE, "cq", "cq36-options-open-to-decision-maker.rq"), encoding="utf-8").read()))
gen = sorted(short(r[0]) for r in data.query(FR))
check("'Requires': the general reading of the funding rule (ops/funding-rule.rq) gives the same answer as CQ36", gen == cq36 and gen == ["I001"], f"{gen} and {cq36}")
no_ma = Graph(); no_ma += data; no_ma.remove((EXN.MA1, None, None))
check("'Requires': without its marketing authorisation, zelvatrine no longer satisfies the rule", sorted(short(r[0]) for r in no_ma.query(FR)) == [])
early = sorted(short(r[0]) for r in data.query(FR.replace('"2026-06-01"', '"2026-01-01"')))
check("'Requires': before the positive recommendation (1 January 2026) no technology satisfies the rule", early == [], str(early))
neg = Graph(); neg += data
neg.add((EXN.REC_NEG, RDF.type, R["0000083"])); neg.add((EXN.REC_NEG, R["1000059"], EXN.I001)); neg.add((EXN.REC_NEG, P.observationDate, Literal("2026-03-15", datatype=XSD.date)))
neg.add((EXN.REC_NEG, P.decision, Literal("not recommended")))
check("'Requires': a negative recommendation of the same date as the positive one defeats it", sorted(short(r[0]) for r in neg.query(FR)) == [])
empty = Graph(); empty += data; empty.remove((EXN.RULE1, R["1000076"], None))
check("'Requires': a rule that requires nothing is satisfied by nothing", sorted(short(r[0]) for r in empty.query(FR)) == [])
MA = R["0000108"]
before = set(data.subjects(RDF.type, MA)); closed = Graph(); closed += ont; closed += load(*EX); rl_errors(closed)
after = set(closed.subjects(RDF.type, MA))
check("'Requires' under OWL: reasoning infers no marketing authorisation and links no rule to any record (punning is not existence)",
      after == before and not [o for o in closed.objects(EXN.RULE1, None) if isinstance(o, URIRef) and (o, RDF.type, MA) in closed])
PV = open(os.path.join(HERE, "ops", "public-view.rq"), encoding="utf-8").read()
# Independent test (review A): plant a confidential price with its uncertainty, a chain of records calculated from it and a
# result reached through a derived estimate, each holding a distinctive number; run the public view; then look for those
# numbers anywhere in the output, without using the query's own logic. A public control value must survive.
from rdflib import BNode as _B
T_ = Namespace("https://healtheconomics.wiki/ontologies/rheo/test/")
plant = Graph()
def lit(x): return Literal(x, datatype=XSD.decimal)
SECRET = {"price": 913.37, "se": 17.31, "lower": 880.11, "upper": 946.63, "shape": 2783.4, "derived": 1826.74, "cost": 9133.7,
          "total": 9583.7, "adjusted": 9871.211, "incremental": 4419.79, "result": 0.4137, "corr": 0.3719}
def vals(s_, x_):
    b_ = _B(); return [(s_, OBO.OBI_0001938, b_), (b_, RDF.type, OBO.OBI_0001931), (b_, OBO.OBI_0001937, lit(x_))]
def part(s_, stato, x_):
    p_ = _B(); return [(s_, OBO.BFO_0000051, p_), (p_, RDF.type, stato)] + vals(p_, x_)
for s_, p_, o_ in [
        (T_.PRICE, RDF.type, R["0000014"]), *vals(T_.PRICE, SECRET["price"]), (T_.PRICE, P.isConfidential, Literal(True)), (T_.PRICE, R["1000006"], T_.UNC),
        (T_.UNC, RDF.type, R["0000019"]), *part(T_.UNC, OBO.STATO_0000562, SECRET["se"]), (T_.UNC, P.lowerLimit, lit(SECRET["lower"])), (T_.UNC, P.upperLimit, lit(SECRET["upper"])),
        (T_.UNC, P.distributionParameterText, Literal(f"shape={SECRET['shape']}; scale=0.32816")), (T_.UNC, R["1000111"], T_.PAR), *vals(T_.PAR, SECRET["shape"]),
        (T_.DER, R["1000026"], T_.PRICE), *vals(T_.DER, SECRET["derived"]),
        (T_.COST, R["1000048"], T_.PRICE), *vals(T_.COST, SECRET["cost"]),
        (T_.TOT, R["1000100"], T_.COST), (T_.TOT, R["1000100"], EXN.CRN_RU1), *vals(T_.TOT, SECRET["total"]),
        (T_.ADJ, R["1000101"], T_.TOT), *vals(T_.ADJ, SECRET["adjusted"]),
        (T_.INC, R["1000105"], T_.ADJ), (T_.INC, R["1000105"], T_.PUB), *vals(T_.INC, SECRET["incremental"]),
        (T_.A, R["1000010"], T_.DER), (T_.RUN, R["1000018"], T_.A), (T_.RES, R["1000019"], T_.RUN), *vals(T_.RES, SECRET["result"]),
        (T_.CORR, R["1000113"], T_.UNC), *part(T_.CORR, OBO.STATO_0000142, SECRET["corr"]),
        (T_.PUB, RDF.type, R["0000172"]), *vals(T_.PUB, 4242.42)]:
    plant.add((s_, p_, o_))
pub_view = (data + plant).query(PV).graph
def appears(x):
    for o_ in pub_view.objects():
        if isinstance(o_, Literal):
            try:
                if abs(float(o_) - x) < 1e-9: return True
            except (TypeError, ValueError):
                if str(x) in str(o_): return True
    return False
leaked = [k for k, v in SECRET.items() if appears(v)]
check(f"'Is confidential': none of the {len(SECRET)} planted values derived from a confidential price (its uncertainty, a derived estimate, a cost record, "
      "a total, an adjustment, an incremental cost, a result without a currency, a correlation) appears in the public view", not leaked, ", ".join(leaked))
check("'Is confidential': the planted public control value stays in the public view", appears(4242.42))
public = data.query(PV).graph
for name, node in (("the confidential net price PRA_net", EXN.PRA_net), ("the confidential unit cost C301", EXN.C301), ("C301's standard error", EXN.UNC_C301),
                   ("the budget impact result R303 computed with C301", EXN.R303), ("a payment under the confidential outcomes-based agreement", EXN.PAY_OB1)):
    # the numbers of the record, of its value specification and of its STATO parts (audit round 2 fix, F5)
    held = [node] + list(public.objects(node, OBO.OBI_0001938)) + [v_ for p_ in public.objects(node, OBO.BFO_0000051) for v_ in [p_] + list(public.objects(p_, OBO.OBI_0001938))]
    check(f"'Is confidential': {name} is withheld from the public view of the release data",
          not [o_ for h_ in held for o_ in public.objects(h_, None) if isinstance(o_, Literal) and o_.datatype in (XSD.decimal, XSD.double, XSD.integer)])
check("'Is confidential': a non-confidential value (the S2 ambulance cost) stays in the public view", num(public, EXN.CRN_RU1) == Literal("450.0", datatype=XSD.decimal))
u017 = EXN.U017
check("'Record status': the approved estimate U017 names its reviewer, review date and approval scope (BAD71 and BAD72 show the rejections)",
      data.value(u017, P.recordStatus) == Literal("approved") and data.value(u017, R["1000099"]) and data.value(u017, P.reviewDate) and data.value(u017, P.approvalScope))

say(""); say("## 9b. Concepts and types (Darrin Baines's brief, 15 October 2026)")
import csv as _csv, html as _html
PURL_T = str(R)
_ty_raw = open(os.path.join(HERE, "types", "rheo-types.json"), encoding="utf-8").read()
TY_PURLS = [t_["class_iri"] for t_ in json.loads(_ty_raw)["types"]]
TY = json.loads(_ty_raw)
REC = {t_["class_iri"]: t_ for t_ in TY["types"]}
CONCEPT = "https://healtheconomics.wiki/concept/"
with open(os.path.join(ROOT, "mappings", "rheo-heo.sssom.tsv"), encoding="utf-8") as f_:
    rows_ = list(_csv.reader((l_ for l_ in f_ if not l_.startswith("#")), delimiter="\t"))
SSSOM = [dict(zip(rows_[0], r_)) for r_ in rows_[1:]]
typed = ont + load(*EX, EDGE); typed += typed.query(RNI_RULE).graph
with open(os.path.join(HERE, "types", "heo-concepts-checked.csv"), encoding="utf-8") as f_:
    LIVE_CONCEPTS = {r_["slug"]: r_["canonical_uri"] for r_ in _csv.DictReader(f_) if r_["status"] == "PUBLISHED"}
RNI_TXT = source_text("rheo-rni-edit.owl")
# The release also states parents that the reasoner inferred. The records show the parent stated in the source files.
STATED = {(OBO[a_], OBO[b_]) for a_, b_ in re.findall(r"^SubClassOf\(obo:(\w+) obo:(\w+)\)", EDIT_TXT + "\n" + UNC_TXT + "\n" + RNI_TXT, re.M)}
def ancestors(c):
    out = [c]
    while True:
        ps = sorted((p_ for p_ in ont.objects(out[-1], RDFS.subClassOf) if isinstance(p_, URIRef)), key=lambda x_: ((out[-1], x_) not in STATED, not str(x_).startswith(str(R)), str(x_)))
        if not ps: return out
        out.append(ps[0])
def type_checks(iri, concept=None):
    """Independent checks of one type record against the ontology, the mapping file, the example data and the page files."""
    c = URIRef(iri); t_ = REC.get(iri); problems = []
    if t_ is None: return ["no type record"]
    if iri.startswith(CONCEPT) or not iri.startswith(str(R)) or (c, RDF.type, OWL.Class) not in ont: problems.append("class IRI")
    if concept and CONCEPT + concept == iri: problems.append("concept URI used as the type IRI")
    d_ = str(ont.value(c, OBO.IAO_0000115) or "")
    if not d_ or t_["definition"] != d_ or len(re.findall(r"[.!?](\s|$)", d_)) > 2: problems.append("definition")
    anc = ancestors(c)
    if [x["iri"] for x in t_["classification_path"]] != [str(a_) for a_ in anc] or anc[-1] != OBO.BFO_0000001 or not ({OBO.BFO_0000002, OBO.BFO_0000003} & set(anc)):
        problems.append("BFO path")
    if t_["immediate_parent"]["iri"] != str(anc[1]): problems.append("immediate parent")
    rows = [m_ for m_ in SSSOM if m_["subject_id"] == "RHEO:" + iri[len(str(R)):]]
    if concept:
        hit = [m_ for m_ in rows if m_["object_id"] == "hewc:" + concept]
        if not hit or any(m_["predicate_id"] == "skos:exactMatch" or not m_["comment"].strip() for m_ in hit): problems.append("mapping")
        if CONCEPT + concept not in [m_["concept_url"] for m_ in t_["linked_heo_concepts"]]: problems.append("concept link on the page")
    if any(m_["predicate_id"] == "skos:exactMatch" or not m_["comment"].strip() for m_ in rows): problems.append("unjustified or exact mapping")
    # mappings on the record agree with the mapping file, point at live HEO concept pages, or the record says there is none yet
    if sorted("hewc:" + m_["concept_slug"] for m_ in t_["linked_heo_concepts"]) != sorted(m_["object_id"] for m_ in rows if m_["object_id"].startswith("hewc:")):
        problems.append("record and mapping file disagree")
    if not t_["linked_heo_concepts"] and t_["heo_concept_status"] != "no HEO concept yet": problems.append("no concept and no 'no HEO concept yet'")
    for m_ in t_["linked_heo_concepts"]:
        if m_["concept_url"] != CONCEPT + m_["concept_slug"] or LIVE_CONCEPTS.get(m_["concept_slug"]) != m_["concept_url"]: problems.append(f"concept {m_['concept_slug']} not live")
    b_ = t_.get("bfo_classification") or {}
    if not b_.get("top_category") or b_["top_category"]["iri"] not in (str(OBO.BFO_0000002), str(OBO.BFO_0000003)) or b_["top_category"]["iri"] not in [str(a_) for a_ in anc]:
        problems.append("BFO classification")
    if not t_["relationships"] or [r_ for r_ in t_["relationships"] if r_["value"] in ("", "any", "used in the examples", "one of several kinds")]:
        problems.append("relationships")
    ex_ = t_["example_instance"]
    if not ex_: problems.append("example")
    elif ex_.get("iri") and not any((URIRef(ex_["iri"]), RDF.type, k_) in typed for k_ in [c] + [s_ for s_ in ont.transitive_subjects(RDFS.subClassOf, c)]):
        problems.append("example is not an instance of the type")
    if t_["page_path"] != "/types/" + re.sub(r"[^a-z0-9]+", "-", str(ont.value(c, RDFS.label)).lower()).strip("-") or t_["robots"] != "noindex": problems.append("page address")
    return problems
NAMES = {"0000013": "Cost estimate", "0000014": "Unit cost estimate", "0000172": "Cost record", "0000073": "Costing process",
         "0000057": "Resource use process", "0000071": "Resource use record"}
for concept, ids in (("cost", ["0000013", "0000014", "0000172", "0000073"]), ("resource-use", ["0000057", "0000071", "0000015"])):
    for nid in ids:
        pr = type_checks(str(R[nid]), concept)
        nm = REC[str(R[nid])]["type_name"]
        if nid in NAMES and nm != NAMES[nid]: pr.append(f"name {nm!r}")
        check(f"{CONCEPT}{concept} and the type {nm} (RHEO_{nid}): different URIs; definition, BFO path, mapping, example and page address verified", not pr, ", ".join(pr))
for pg, nid, concept in (("resource-use-process.html", "0000057", "resource-use"), ("cost-record.html", "0000172", "cost")):
    h_ = open(os.path.join(HERE, "types", pg), encoding="utf-8").read()
    ok_ = (PURL_T + nid in h_ and CONCEPT + concept in h_ and '<meta name="robots" content="noindex">' in h_ and "Type definition" in h_
           and _html.escape(REC[str(R[nid])]["definition"]) in h_)
    check(f"Example page types/{pg}: shows the class URI, the definition, the link to {CONCEPT}{concept}, the 'Type definition' category and a noindex robots tag", ok_)
check("No robots.txt in the package (noindex is not implemented by blocking crawlers)", not os.path.exists(os.path.join(HERE, "robots.txt")) and not os.path.exists(os.path.join(HERE, "types", "robots.txt")))
fails = {iri: type_checks(iri) for iri in REC}
bad = {k_: v_ for k_, v_ in fails.items() if v_}
check(f"All {len(REC)} published RHEO types: none uses a concept URI; each has a definition, one parent, a BFO path and top category, real relationships, an example, a /types/ address, "
      "and either live, justified, non-exact links to HEO concept pages matching the mapping file or the note 'no HEO concept yet'",
      not bad, "; ".join(f"{short(k_)}: {', '.join(v_)}" for k_, v_ in list(bad.items())[:6]))
live = {str(c_) for c_ in ont.subjects(RDF.type, OWL.Class) if str(c_).startswith(str(R)) and (c_, OWL.deprecated, Literal(True)) not in ont}
check("Every type record gives its class IRI as an OBO PURL", bool(TY_PURLS) and all(x.startswith(PURL_T) for x in TY_PURLS), str([x for x in TY_PURLS if not x.startswith(PURL_T)][:3]))
check("Every live RHEO class has a type record, and every record is a live RHEO class", live == set(REC), str(sorted(short(x) for x in live ^ set(REC))[:5]))
check("No class in the ontology uses a HEO concept URI", not [c_ for c_ in ont.subjects(RDF.type, OWL.Class) if str(c_).startswith(CONCEPT)])
check("Page addresses are unique", len({t_["page_path"] for t_ in TY["types"]}) == len(TY["types"]))
check("Changed labels keep their class IRIs and record the old label as an alternative label",
      str(ont.value(R["0000059"], RDFS.label)) == "payment process" and "payment" in [str(x) for x in ont.objects(R["0000059"], OBO.IAO_0000118)]
      and str(ont.value(R["0000068"], RDFS.label)) == "replacement transition record" and "replacement transition" in [str(x) for x in ont.objects(R["0000068"], OBO.IAO_0000118)])
say(f"  - {len(REC)} type records in types/rheo-types.json and types/rheo-types.csv; {sum(1 for x in TY['types'] if x['linked_heo_concepts'])} link HEO concepts, "
    f"{sum(1 for x in TY['types'] if not x['linked_heo_concepts'])} say 'no HEO concept yet'; concepts checked against the {TY['audit']['heo_file_checked']}")

say(""); say("## 10. Worked evaluation (worked_evaluation.py)")
try: os.remove(os.path.join(HERE, "worked-evaluation.json"))   # never read a stale result
except OSError: pass
proc = subprocess.run([sys.executable, os.path.join(HERE, "worked_evaluation.py")], cwd=HERE, capture_output=True, text=True)
try:
    we = json.load(open(os.path.join(HERE, "worked-evaluation.json"), encoding="utf-8"))
except Exception as exc:
    we = {"clean_findings": ["not run"], "results": [], "all_caught": False}; say(f"  - could not read worked-evaluation.json: {exc}; {proc.stderr[-400:]}")
check("The clean records pass every check (record rules, module rules, OWL 2 RL, RNI rule)", not we["clean_findings"], str(we["clean_findings"][:2]))
for r in we["results"]:
    if r["check"] == "also reported": continue
    check(f"{r['id']} {r['error']}: caught by {r['check']}", r["caught"], r["message"][:140] if r["caught"] else f"expected a finding mentioning '{r['expected']}'")
say("The trace and the full table are in worked-evaluation-report.md.")
say(""); say("OVERALL: " + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
open(os.path.join(HERE, "demo-report.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
sys.exit(0 if ok_all else 1)
