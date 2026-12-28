# -*- coding: utf-8 -*-
"""RHEO 0.3.0: type definition page data (Darrin Baines's brief of 15 October 2026, "HEO concepts and RHEO type definitions").

Policy. HEO identifies concepts and organises their meanings with SKOS; RHEO defines types, each classified within BFO, with
its own persistent IRI, name, definition and relationships. A concept and its type have different identities even when
their names are alike. A type definition page describes a RHEO class; the page and the class it describes are distinct.

Writes, from the RHEO data (so that the website and the ontology stay consistent):
  types/rheo-types.json   one record per published RHEO type (core, RNI module, uncertainty module), plus the IRI audit
  types/rheo-types.csv    the same records, one row each
  types/resource-use-process.html, types/cost-record.html   example type definition pages for the website developer
Each record has the fields of the brief's template: type name, class IRI, definition, immediate parent, BFO classification
path (showing any intermediate step from a reused ontology), relationships, linked HEO concepts with their /concept/ URLs,
an example instance, source, version and review status, and the proposed page address /types/<slug of the label>.
Pages carry <meta name="robots" content="noindex">; nothing is blocked in robots.txt, so crawlers can read that instruction.
Run after a release build: python src/write_types.py [folder of the website's catalog export]"""
import csv, glob, html, json, os, re, sys
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, OWL, XSD

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
R = Namespace("http://purl.obolibrary.org/obo/RHEO_"); OBO = Namespace("http://purl.obolibrary.org/obo/")
CONCEPT = "https://healtheconomics.wiki/concept/"; SITE = "https://healtheconomics.wiki"
ROOT = os.path.dirname(PKG)   # the repository root, where the release files are
# Every term is defined by rheo.owl, and the release merges the uncertainty component into it, so the terms of the two modules
# are told apart by the source file that defines them. A module file also repeats the annotations of a few core terms it uses.
def source_text(name): return open(os.path.join(ROOT, "src", "ontology", name), encoding="utf-8").read()
def defined_in(name): return {R[i] for i in re.findall(r"^AnnotationAssertion\(rdfs:isDefinedBy obo:RHEO_(\d{7}) ", source_text(name), re.M)}
CORE_TERMS, RNI_TERMS = defined_in("rheo-edit.owl"), defined_in("rheo-rni-edit.owl")
def module(c): return "core" if c in CORE_TERMS else "RNI module" if c in RNI_TERMS else "uncertainty module"
SOURCES = {"BFO": "BFO 2020", "IAO": "IAO", "COB": "COB", "OBI": "OBI", "STATO": "STATO", "OGMS": "OGMS", "OMRSE": "OMRSE", "NCBITaxon": "NCBI Taxonomy", "VO": "VO"}
VERSION = "0.5.1"
FORMER = {r["rheo_id"][5:]: r["former_iri"] for r in csv.DictReader(open(os.path.join(os.path.dirname(PKG), "iri-map.tsv"), encoding="utf-8"), delimiter="\t")}
PRODUCT_PURL = {"core": "http://purl.obolibrary.org/obo/rheo.owl", "uncertainty module": "http://purl.obolibrary.org/obo/rheo.owl",
                "RNI module": "http://purl.obolibrary.org/obo/rheo/rheo-rni.owl"}
REVIEW = ("Alpha (pre-1.0). Checked by two independent reviewers on 16 October 2026 and revised; not yet approved by the creators.")

def load(*files):
    g = Graph()
    for f in files: g.parse(os.path.join(PKG, f), format="xml" if f.endswith(".owl") else "turtle")
    return g
ont = load("../rheo.owl", "../rheo-rni.owl")   # the release files; rheo.owl holds the import modules and the uncertainty component
EXAMPLES = ["examples/rheo-example-u017.ttl", "examples/rheo-example-uncertainty.ttl"] + sorted(
    os.path.relpath(f, PKG) for f in glob.glob(os.path.join(PKG, "examples", "scenarios", "*.ttl"))) + ["examples/rheo-example-edge-cases-valid.ttl"]
data = load(*EXAMPLES)
EDGE_ONLY = set(load("examples/rheo-example-edge-cases-valid.ttl").subjects()) - set(load(*EXAMPLES[:-1]).subjects())
order = lambda s: (s in EDGE_ONLY, str(s))   # prefer the worked example and scenarios to the edge cases
data += (ont + data).query(open(os.path.join(PKG, "cq", "rni-rules.rq"), encoding="utf-8").read()).graph   # RNI types are computed by the rule
def subclasses(c):
    out, todo = {c}, [c]
    while todo:
        x = todo.pop()
        for s in ont.subjects(RDFS.subClassOf, x):
            if isinstance(s, URIRef) and s not in out: out.add(s); todo.append(s)
    return out
XSD_WORDS = {"string": "text", "decimal": "a decimal number", "boolean": "true or false", "dateTime": "a date and time", "anyURI": "a web address",
             "positiveInteger": "a positive whole number", "integer": "a whole number"}
# Since the audit round 2 fix (F5) the values of uncertainty and correlation specifications are parts typed with STATO
# classes that the import modules do not hold. Their labels, taken from the pinned STATO release 2026-04-20 (the STATO
# mirror) on 22 November 2026, so that these parts are named in the type records instead of giving an empty value.
PROFILE_PART_LABELS = {OBO.STATO_0000562: "standard error of estimate", OBO.STATO_0000177: "beta distribution",
                       OBO.STATO_0000268: "Gamma distribution", OBO.STATO_0000438: "log normal distribution",
                       OBO.STATO_0000227: "normal distribution", OBO.STATO_0000142: "correlation coefficient",
                       OBO.STATO_0000201: "Spearman's rank correlation coefficient",
                       OBO.STATO_0000280: "Pearson's correlation coefficient", OBO.STATO_0000301: "covariance"}
def lab(u):
    if str(u).startswith("http://www.w3.org/2001/XMLSchema#"): return XSD_WORDS.get(str(u).rsplit("#", 1)[-1], str(u).rsplit("#", 1)[-1])
    return str(ont.value(u, RDFS.label) or data.value(u, RDFS.label) or PROFILE_PART_LABELS.get(u) or str(u).rsplit("/", 1)[-1])
def curie(u):
    u = str(u)
    if u.startswith(str(R)): return "RHEO:" + u[len(str(R)):]
    if u.startswith(str(OBO)): return u[len(str(OBO)):].replace("_", ":", 1)
    return u
def source(u):
    u = str(u)
    if u.startswith(str(R)): return "RHEO"
    return SOURCES.get(u[len(str(OBO)):].split("_")[0], "external") if u.startswith(str(OBO)) else "external"
def slug(label): return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
def sentence(label): return label[:1].upper() + label[1:]
# the release also states parents that the reasoner inferred; the records show the parent stated in the source files
STATED = {(OBO[a], OBO[b]) for name in ("rheo-edit.owl", "components/rheo-uncertainty.owl", "rheo-rni-edit.owl")
          for a, b in re.findall(r"^SubClassOf\(obo:(\w+) obo:(\w+)\)", source_text(name), re.M)}
def parent(c):
    ps = sorted((p for p in ont.objects(c, RDFS.subClassOf) if isinstance(p, URIRef)), key=lambda x: ((c, x) not in STATED, not str(x).startswith(str(R)), str(x)))
    return ps[0] if ps else None
def path(c):
    out, seen = [], set()
    while c is not None and c not in seen:
        seen.add(c); out.append(c); c = parent(c)
    return out
def in_union(node, c):
    if node == c: return True
    lst = ont.value(node, OWL.unionOf)
    return lst is not None and c in list(ont.items(lst))

# ------------------------------------------------------------------ mappings (concept to type), from the SSSOM file
maps = {}
with open(os.path.join(ROOT, "mappings", "rheo-heo.sssom.tsv"), encoding="utf-8") as f:
    rows = list(csv.reader((l for l in f if not l.startswith("#")), delimiter="\t"))
head = rows[0]
for r in rows[1:]:
    d = dict(zip(head, r))
    if d["subject_id"].startswith("RHEO:") and d["object_id"].startswith("hewc:"):
        maps.setdefault(R[d["subject_id"][5:]], []).append({"concept_slug": d["object_id"][5:], "concept_url": CONCEPT + d["object_id"][5:],
                                                             "match": d["predicate_id"], "justification": d["comment"]})
# the live HEO concepts: the website's catalog export (concepts and dictionary), status PUBLISHED
sys.path.insert(0, HERE)
from concept_links_0_3_0 import NO_CONCEPT
catalog = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.expanduser("~"), "Downloads", "exports", "catalog-2026-10-17a")
LIVE = {}
for fn in ("concepts.csv", "dictionary.csv"):
    fp = os.path.join(catalog, fn)
    if os.path.exists(fp):
        for r in csv.DictReader(open(fp, encoding="utf-8")):
            if r["Status"] == "PUBLISHED": LIVE[r["Slug"]] = {"name": r["Concept Name"], "uri": r["Canonical URI"], "status": r["Status"]}
heo_slugs = set(LIVE) if LIVE else None
heo_path = catalog
for links in maps.values():
    for m in links:
        m["concept_name"] = LIVE.get(m["concept_slug"], {}).get("name", "")
        m["live_in_catalog"] = m["concept_slug"] in LIVE and LIVE[m["concept_slug"]]["uri"] == m["concept_url"]
REUSED = [(OBO.RO_0000057, OBO.BFO_0000015, OBO.BFO_0000040, "RO (has participant: process to continuant; shown here for material entities)"),
          (OBO.BFO_0000055, OBO.BFO_0000015, OBO.BFO_0000017, "BFO 2020"), (OBO.RO_0000087, OBO.BFO_0000004, OBO.BFO_0000023, "RO"),
          (OBO.BFO_0000066, OBO.BFO_0000015, OBO.BFO_0000004, "BFO 2020"), (OBO.BFO_0000050, OBO.BFO_0000015, OBO.BFO_0000015, "RO (part of, for processes)"),
          (OBO.OBI_0000293, OBO.COB_0000082, OBO.BFO_0000002, "OBI"), (OBO.OBI_0000299, OBO.COB_0000082, OBO.BFO_0000002, "OBI")]
for _p, _d, _r, _s in REUSED:
    for _x in (_d, _r):
        if ont.value(_x, RDFS.label) is None: ont.add((_x, RDFS.label, Literal({"BFO_0000040": "material entity", "BFO_0000017": "realizable entity",
              "BFO_0000004": "independent continuant", "BFO_0000023": "role", "BFO_0000015": "process", "COB_0000082": "planned process",
              "BFO_0000002": "continuant"}[str(_x).rsplit("/", 1)[-1]], lang="en")))
def range_labels(node):
    if node is None: return []
    if isinstance(node, URIRef): return [lab(node)]
    lst = ont.value(node, OWL.unionOf)
    return [lab(x) for x in ont.items(lst)] if lst is not None else []
def members(node):
    if node is None: return []
    lst = ont.value(node, OWL.unionOf)
    return list(ont.items(lst)) if lst is not None else [node]
def kinds_of(values):
    out = set()
    for o in values:
        if isinstance(o, Literal): out.add(lab(o.datatype) if o.datatype is not None else "text")
        else:
            ts = [x for x in data.objects(o, RDF.type) if (x, RDF.type, OWL.Class) in ont]
            if not ts: ts = [x for x in data.objects(o, RDF.type) if x in PROFILE_PART_LABELS]   # STATO-typed parts (F5)
            out.update(lab(x) for x in ts)
    return sorted(out)

# ------------------------------------------------------------------ one record per published RHEO type
PREFER = {R["0000057"]: URIRef("https://healtheconomics.wiki/ontologies/rheo/example/RUP03_bed")}
types = []
classes = sorted({c for c in ont.subjects(RDF.type, OWL.Class) if isinstance(c, URIRef) and str(c).startswith(str(R))
                  and (c, OWL.deprecated, Literal(True)) not in ont}, key=str)
for c in classes:
    label = lab(c); p = parent(c); chain = path(c)
    anc = path(c); anc_set = set(anc)
    inst = [s for s in data.subjects(RDF.type, c) if isinstance(s, URIRef)]
    sub_inst = sorted({s for k in subclasses(c) for s in data.subjects(RDF.type, k) if isinstance(s, URIRef)}, key=str)
    pick = PREFER.get(c) if PREFER.get(c) in inst else (sorted([s for s in inst if data.value(s, RDFS.label)], key=order)
            or sorted([s for s in sub_inst if data.value(s, RDFS.label)], key=order) or sorted(inst, key=order) or sorted(sub_inst, key=order) or [None])[0]
    # relationships from the ontology: declared domains and ranges on the type or a RHEO ancestor, OWL restrictions, then the
    # relations its instances use in the example data; each value names the kinds of thing at the other end
    rels, seen = [], set()
    for prop in sorted(set(ont.subjects(RDF.type, OWL.ObjectProperty)) | set(ont.subjects(RDF.type, OWL.DatatypeProperty)), key=str):
        if (prop, OWL.deprecated, Literal(True)) in ont or not str(prop).startswith((str(R), str(OBO))): continue
        dom, rng = ont.value(prop, RDFS.domain), ont.value(prop, RDFS.range)
        holder = next((m for m in members(dom) if m in anc_set), None)
        if holder is not None and (prop, "out") not in seen:
            vals = range_labels(rng) or kinds_of([o for s in sub_inst for o in data.objects(s, prop)])
            how = "declared range" if range_labels(rng) else ("kinds of value in the examples" if vals else "property definition")
            if not vals: vals = [str(ont.value(prop, OBO.IAO_0000115))]
            seen.add((prop, "out"))
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "outgoing", "value": "; ".join(vals),
                         "basis": "declared domain" + ("" if holder == c else f", inherited from {lab(holder)}"), "value_basis": how})
        rholder = next((m for m in members(rng) if m in anc_set), None)
        if rholder is not None and (prop, RDF.type, OWL.ObjectProperty) in ont and (prop, "in") not in seen:
            vals = range_labels(dom) or kinds_of([s for o in sub_inst for s in data.subjects(prop, o)])
            how = "declared domain" if range_labels(dom) else ("kinds of record in the examples" if vals else "property definition")
            if not vals: vals = [str(ont.value(prop, OBO.IAO_0000115))]
            seen.add((prop, "in"))
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "incoming", "value": "; ".join(vals),
                         "basis": "declared range" + ("" if rholder == c else f", inherited from {lab(rholder)}"), "value_basis": how})
    # relations reused from RO, BFO and OBI, with the domain and range their source ontologies give them (RHEO declares
    # them without), so that processes, roles and material entities show the relations that apply to every instance
    for prop, d_, r_, src_ in REUSED:
        if d_ in anc_set and (prop, "out") not in seen:
            seen.add((prop, "out"))
            vals = kinds_of([o for s in sub_inst for o in data.objects(s, prop)]) or [lab(r_)]
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "outgoing", "value": "; ".join(vals),
                         "basis": f"domain {lab(d_)} in {src_}", "value_basis": "kinds of value in the examples" if sub_inst and vals != [lab(r_)] else f"range in {src_}"})
        observed_in = kinds_of([s for o in sub_inst for s in data.subjects(prop, o)])
        if r_ in anc_set and (prop, "in") not in seen and (observed_in or src_ != "OBI"):
            seen.add((prop, "in"))
            vals = observed_in or [lab(d_)]
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "incoming", "value": "; ".join(vals),
                         "basis": f"range {lab(r_)} in {src_}", "value_basis": "kinds of thing in the examples" if vals != [lab(d_)] else f"domain in {src_}"})
    for restr in ont.objects(c, RDFS.subClassOf):
        if isinstance(restr, URIRef): continue
        prop = ont.value(restr, OWL.onProperty)
        if prop is None: continue
        if ont.value(restr, OWL.someValuesFrom) is not None:
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "outgoing", "value": "; ".join(range_labels(ont.value(restr, OWL.someValuesFrom))),
                         "basis": "OWL restriction: at least one", "value_basis": "restriction"})
        elif ont.value(restr, OWL.maxCardinality) is not None:
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "outgoing", "value": "at most " + str(ont.value(restr, OWL.maxCardinality)),
                         "basis": "OWL restriction: at most", "value_basis": "restriction"})
    for s in sub_inst:
        for prop in sorted(set(data.predicates(s)), key=str):
            if not str(prop).startswith((str(R), str(OBO))) or (prop, OWL.deprecated, Literal(True)) in ont: continue
            if (prop, RDF.type, OWL.ObjectProperty) not in ont and (prop, RDF.type, OWL.DatatypeProperty) not in ont: continue
            if (prop, "out") in seen: continue
            seen.add((prop, "out"))
            vals = kinds_of([o for s2 in sub_inst for o in data.objects(s2, prop)])
            rels.append({"property": lab(prop), "property_iri": str(prop), "direction": "outgoing" if (prop, RDF.type, OWL.ObjectProperty) in ont else "data",
                         "value": "; ".join(vals), "basis": "used by instances in the examples", "value_basis": "kinds of value in the examples"})
    example = None
    if pick is not None:
        example = {"iri": str(pick), "label": str(data.value(pick, RDFS.label) or curie(pick).rsplit("/", 1)[-1]), "source": "RHEO example data (fictional)"}
    elif ont.value(c, OBO.IAO_0000112):
        example = {"iri": None, "label": str(ont.value(c, OBO.IAO_0000112)), "source": "example of usage in the ontology"}
    bfo = next((x for x in chain if source(x).startswith("BFO")), None)
    top = next((x for x in chain if x in (OBO.BFO_0000002, OBO.BFO_0000003)), None)
    types.append({
        "type_name": sentence(label), "label": label, "alternative_labels": sorted(str(a) for a in ont.objects(c, OBO.IAO_0000118)),
        "class_iri": str(c), "curie": curie(c), "module": module(c),
        "definition": str(ont.value(c, OBO.IAO_0000115)),
        "immediate_parent": {"label": lab(p), "iri": str(p), "source": source(p)} if p is not None else None,
        "bfo_classification": {"bfo_class": {"label": lab(bfo), "iri": str(bfo), "curie": curie(bfo)},
                               "top_category": {"label": lab(top), "iri": str(top), "curie": curie(top)} if top is not None else None,
                               "path": " > ".join(f"{lab(x)} ({curie(x)}, {source(x)})" for x in chain)} if bfo is not None else None,
        "classification_path": [{"label": lab(x), "iri": str(x), "curie": curie(x), "source": source(x)} for x in chain],
        "relationships": rels,
        "linked_heo_concepts": maps.get(c, []),
        "heo_concept_status": "linked" if maps.get(c) else "no HEO concept yet",
        "example_instance": example,
        "source": str(ont.value(c, OBO.IAO_0000119)), "version": VERSION, "review_status": REVIEW,
        "editor_notes": [str(n) for n in ont.objects(c, OBO.IAO_0000116)],
        "page_path": "/types/" + slug(label), "page_url": SITE + "/types/" + slug(label), "robots": "noindex",
        "former_iri": FORMER.get(str(c)[len(str(R)):], ""),
        "machine_readable": {"class_iri": str(c), "ontology_file": PRODUCT_PURL[module(c)]}})

# ------------------------------------------------------------------ audit: no type uses a concept URI; definitions and parents
audit = {"types": len(types),
         "types_using_a_concept_uri": [t["class_iri"] for t in types if t["class_iri"].startswith(CONCEPT)],
         "classes_anywhere_in_the_ontology_with_a_concept_uri": sorted(str(c) for c in ont.subjects(RDF.type, OWL.Class) if str(c).startswith(CONCEPT)),
         "types_without_definition": [t["curie"] for t in types if not t["definition"].strip()],
         "types_without_exactly_one_parent": [curie(c) for c in classes if len([p for p in ont.objects(c, RDFS.subClassOf) if isinstance(p, URIRef)]) != 1],
         "types_not_reaching_bfo_entity": [t["curie"] for t in types if t["classification_path"][-1]["iri"] != str(OBO.BFO_0000001)],
         "reused_external_classes_in_paths": sorted({(x["curie"], x["label"]) for t in types for x in t["classification_path"] if x["source"] != "RHEO"}),
         "duplicate_page_paths": sorted({t["page_path"] for t in types if [u["page_path"] for u in types].count(t["page_path"]) > 1}),
         "mapping_concepts_missing_from_heo": None if heo_slugs is None else sorted({m["concept_slug"] for t in types for m in t["linked_heo_concepts"] if not m.get("live_in_catalog")}),
         "heo_file_checked": "catalog export " + os.path.basename(catalog) + " (concepts.csv and dictionary.csv, status PUBLISHED)" if heo_slugs is not None else None,
         "types_without_concept_and_not_listed": [t["curie"] for t in types if not t["linked_heo_concepts"] and t["curie"][5:] not in NO_CONCEPT],
         "types_listed_as_no_concept_but_linked": [t["curie"] for t in types if t["linked_heo_concepts"] and t["curie"][5:] in NO_CONCEPT],
         "types_with_no_heo_concept_yet": [t["curie"] for t in types if not t["linked_heo_concepts"]],
         "placeholder_relationship_values": [t["curie"] for t in types for r in t["relationships"] if r["value"] in ("", "any", "used in the examples", "one of several kinds")],
         "types_without_relationships": [t["curie"] for t in types if not t["relationships"]],
         "types_without_bfo_classification": [t["curie"] for t in types if not t["bfo_classification"] or not t["bfo_classification"]["top_category"]],
         "exact_matches": [t["curie"] for t in types for m in t["linked_heo_concepts"] if m["match"] == "skos:exactMatch"]}
audit["reused_external_classes_in_paths"] = [{"curie": a, "label": b} for a, b in audit["reused_external_classes_in_paths"]]
os.makedirs(os.path.join(PKG, "types"), exist_ok=True)
json.dump({"title": "RHEO type definitions", "version": VERSION,
           "policy": "HEO identifies concepts (SKOS). RHEO defines types classified within BFO. A concept and its type have different identities, "
                     "and no RHEO type uses a HEO concept URI. A type definition page and the class it describes are also distinct.",
           "indexing": "Type definition pages carry a noindex robots meta tag and are not blocked in robots.txt, so crawlers can read the tag.",
           "identifiers": "class_iri, the parent and path IRIs and the property IRIs are OBO PURLs (http://purl.obolibrary.org/obo/RHEO_nnnnnnn); "
                   "former_iri is the healtheconomics.wiki IRI the term had up to 0.4.0, empty for the IDs first issued in 0.5.1. "
                   "ontology_file is the PURL of the product that holds the class.",
    "audit": audit, "types": types}, open(os.path.join(PKG, "types", "rheo-types.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
with open(os.path.join(PKG, "types", "rheo-types.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["type_name", "class_iri", "former_iri", "module", "definition", "immediate_parent", "immediate_parent_iri", "bfo_classification", "bfo_top_category", "classification_path",
                "relationships", "linked_heo_concepts", "example_instance", "source", "version", "review_status", "page_path", "robots", "alternative_labels"])
    for t in types:
        w.writerow([t["type_name"], t["class_iri"], t["former_iri"], t["module"], t["definition"], t["immediate_parent"]["label"], t["immediate_parent"]["iri"],
                    t["bfo_classification"]["bfo_class"]["label"], t["bfo_classification"]["top_category"]["label"], t["bfo_classification"]["path"],
                    "; ".join(f"{r['property']} ({r['direction']}): {r['value']}" for r in t["relationships"]),
                    "; ".join(f"{m['concept_url']} ({m['match']})" for m in t["linked_heo_concepts"]) or "no HEO concept yet",
                    (t["example_instance"] or {}).get("label", ""), t["source"], t["version"], t["review_status"], t["page_path"], t["robots"],
                    "; ".join(t["alternative_labels"])])

# ------------------------------------------------------------------ two example pages for the website developer
CSS = """:root{--bg:#faf6ee;--card:#fffdf8;--ink:#2b2a27;--muted:#6b6458;--gold:#a8842c;--line:#e5dccb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1d1c1a;--card:#262421;--ink:#ece6da;--muted:#b3aa9a;--gold:#d2ac52;--line:#3a3631}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:860px;margin:0 auto;padding:32px 16px}.kicker{color:var(--gold);text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:600}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:500;font-size:34px;margin:6px 0 4px}h2{font-family:Georgia,serif;font-weight:500;font-size:20px;margin:0 0 8px}
.card{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--gold);border-radius:8px;padding:16px 18px;margin:14px 0}
code{font-size:14px;word-break:break-all}a{color:var(--gold)}ol.path{margin:0;padding-left:20px}table{border-collapse:collapse;width:100%}
td{border-top:1px solid var(--line);padding:6px 4px;vertical-align:top;font-size:15px}.muted{color:var(--muted)}"""
def page(t):
    e = html.escape
    path_items = "".join(f"<li>{e(x['label'])} <span class='muted'>({e(x['curie'])}, {e(x['source'])})</span></li>" for x in t["classification_path"])
    rels = "".join(f"<tr><td>{e(r['property'])}</td><td class='muted'>{e(r['direction'])}</td><td>{e(r['value'])}</td><td class='muted'>{e(r['basis'])}</td></tr>" for r in t["relationships"])
    concepts = "".join(f"<li><a href='{e(m['concept_url'])}'>{e(m['concept_slug'])}</a> <span class='muted'>({e(m['match'])})</span>. {e(m['justification'])}</li>"
                       for m in t["linked_heo_concepts"]) or "<li>No HEO concept yet.</li>"
    ex = t["example_instance"]
    ex_html = (f"{e(ex['label'])}" + (f" <span class='muted'>(<code>{e(ex['iri'])}</code>)</span>" if ex.get("iri") else "")) if ex else "None in the release data."
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(t['type_name'])} | Type definition | RHEO</title>
<link rel="alternate" type="application/json" href="rheo-types.json">
<style>{CSS}</style></head>
<body><main>
<div class="kicker">Type definition</div>
<h1>{e(t['type_name'])}</h1>
<p class="muted">A RHEO type. Its concept page explains the idea; this page defines the type and where it sits in BFO.</p>
<div class="card"><h2>URI</h2><p><code>{e(t['class_iri'])}</code></p><p class="muted">The class IRI is the identifier. This page, at {e(t['page_path'])}, describes the class and is not the class.</p></div>
<div class="card"><h2>Definition</h2><p>{e(t['definition'])}</p></div>
<div class="card"><h2>Parent and BFO classification</h2><p>Immediate parent: {e(t['immediate_parent']['label'])} <span class="muted">({e(curie(URIRef(t['immediate_parent']['iri'])))})</span></p>
<p>BFO classification: {e(t['bfo_classification']['bfo_class']['label'])} <span class="muted">({e(t['bfo_classification']['bfo_class']['curie'])})</span>, under {e(t['bfo_classification']['top_category']['label'])} <span class="muted">({e(t['bfo_classification']['top_category']['curie'])})</span>.</p>
<ol class="path">{path_items}</ol></div>
<div class="card"><h2>Relationships</h2><table>{rels}</table></div>
<div class="card"><h2>Linked HEO concepts</h2><ul>{concepts}</ul><p class="muted">A concept and a type have different identities; similar names do not make them the same.</p></div>
<div class="card"><h2>Example instance</h2><p>{ex_html}</p></div>
<div class="card"><h2>Source, version and review status</h2><p>Definition source: {e(t['source'])}. RHEO version {e(t['version'])} ({e(t['module'])}).</p><p>{e(t['review_status'])}</p>
<p class="muted">Machine-readable: <a href="{e(t['machine_readable']['ontology_file'])}">{e(t['machine_readable']['ontology_file'].rsplit('/', 1)[-1])}</a>, and this record in <a href="rheo-types.json">rheo-types.json</a>.</p></div>
</main></body></html>
"""
with open(os.path.join(PKG, "types", "heo-concepts-checked.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["slug", "concept_name", "status", "canonical_uri"])
    for s in sorted({m["concept_slug"] for t in types for m in t["linked_heo_concepts"]}):
        w.writerow([s, LIVE.get(s, {}).get("name", ""), LIVE.get(s, {}).get("status", "not in the live catalog"), LIVE.get(s, {}).get("uri", "")])
for want in ("resource-use-process", "cost-record"):
    t = next(x for x in types if x["page_path"] == "/types/" + want)
    open(os.path.join(PKG, "types", want + ".html"), "w", encoding="utf-8").write(page(t))
print(f"{len(types)} type records written to types/; audit: concept URIs used as type IRIs {len(audit['types_using_a_concept_uri'])}, "
      f"missing definitions {len(audit['types_without_definition'])}, not exactly one parent {len(audit['types_without_exactly_one_parent'])}, "
      f"not reaching BFO entity {len(audit['types_not_reaching_bfo_entity'])}, duplicate page paths {len(audit['duplicate_page_paths'])}, "
      f"mapped concepts not live in HEO {audit['mapping_concepts_missing_from_heo']}, no HEO concept yet {len(audit['types_with_no_heo_concept_yet'])}, "
      f"placeholder relationships {len(audit['placeholder_relationship_values'])}, without relationships {audit['types_without_relationships']}, "
      f"without BFO classification {len(audit['types_without_bfo_classification'])}, examples {sum(1 for t in types if t['example_instance'])}/{len(types)}")
