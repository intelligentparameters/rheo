# -*- coding: utf-8 -*-
"""Convert RHEO test data, queries and record rules from the obsolete data properties of RHEO 0.5.1 to the RHEO
application profile (audit round 2 fix, item F5, 22 November 2026). Driven by profile/crosswalk-0.5.1.tsv.

Kinds (crosswalk column 'kind'):
  prop        the field is renamed to a profile property (rheop:...), and dates, durations and years get their XSD type
  dct         the field becomes dcterms:issued, typed xsd:date
  vs          the data item's own value: ?x obo:OBI_0001938 [ a obo:OBI_0001931 ; obo:OBI_0001937 value ]
  stato       a STATO-typed part with its value: ?x obo:BFO_0000051 [ a STATO ; obo:OBI_0001938 [ ... value ] ]
  stato-type  the value becomes the rdf:type of a part: ?x obo:BFO_0000051 [ a STATO class ]
The correlation kind (RHEO_2000083) types the coefficient part of the same specification (Pearson STATO_0000280, Spearman
rank STATO_0000201); a covariance part is typed STATO_0000301.

The Turtle conversion works on the text, so that comments survive. graph_convert() is the same conversion on an rdflib
graph and is used to check the text conversion: for every converted file the two results must be isomorphic.
Run: python -I profile_convert.py <tests-odk folder>. The terms are matched by their OBO PURLs; records
that still use the former IRIs (https://healtheconomics.wiki/ontologies/rheo/RHEO_) need those replaced first."""
import csv, glob, os, re, sys
from rdflib import Graph, URIRef, Literal, BNode
from rdflib.namespace import RDF, XSD
from rdflib.compare import isomorphic

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CW_FILE = os.path.join(ROOT, "profile", "crosswalk-0.5.1.tsv")
OBO = "http://purl.obolibrary.org/obo/"
PROF = "http://purl.obolibrary.org/obo/rheo/profile#"
RHEO = "http://purl.obolibrary.org/obo/RHEO_"
DCT_ISSUED = "http://purl.org/dc/terms/issued"
KIND_CLASS = {"pearson": OBO + "STATO_0000280", "spearman rank": OBO + "STATO_0000201", "covariance": OBO + "STATO_0000301"}
STATO_OF = {"2000010": OBO + "STATO_0000562", "2000082": OBO + "STATO_0000142", "2000084": OBO + "STATO_0000301"}


def load_crosswalk(path=CW_FILE):
    cw = {}
    for r in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"):
        num = r["old_iri"].rsplit("_", 1)[1]
        local = r["new_term"].split("#", 1)[1].split(" ")[0] if r["new_term"].startswith(PROF) else None
        cw[num] = {"kind": r["kind"], "local": local, "datatype": r["datatype"]}
    return cw


CW = load_crosswalk()


def target_type(num, lexical):
    """XSD type for a plain literal of this field, or None to keep it plain."""
    dt = CW[num]["datatype"]
    if num == "2000028":  # time horizon: a duration, or the word lifetime
        return XSD.duration if lexical.startswith("P") else None
    if dt.endswith("#date"):
        return XSD.date
    if dt.endswith("#duration"):
        return XSD.duration
    if dt.endswith("#gYear"):
        return XSD.gYear
    return None


# ---------------------------------------------------------------------------------------------------- graph conversion
def graph_convert(g):
    out = Graph()
    for p_, ns in g.namespaces():
        out.bind(p_, ns)
    kinds = {}
    for s, p, o in g:
        sp = str(p)
        if sp.startswith(RHEO) and sp[len(RHEO):] in CW and CW[sp[len(RHEO):]]["kind"] != "datatype":
            continue
        out.add((s, p, o))
    for s, p, o in g:
        sp = str(p)
        if not sp.startswith(RHEO):
            continue
        num = sp[len(RHEO):]
        if num not in CW:
            continue
        k = CW[num]["kind"]
        if k in ("prop", "dct"):
            np_ = URIRef(PROF + CW[num]["local"]) if k == "prop" else URIRef(DCT_ISSUED)
            o2 = o
            if isinstance(o, Literal) and o.datatype is None and o.language is None:
                t = target_type(num, str(o)) if k == "prop" else XSD.date
                if t is not None:
                    o2 = Literal(str(o), datatype=t)
            out.add((s, np_, o2))
        elif k == "vs":
            b = BNode()
            out.add((s, URIRef(OBO + "OBI_0001938"), b)); out.add((b, RDF.type, URIRef(OBO + "OBI_0001931"))); out.add((b, URIRef(OBO + "OBI_0001937"), o))
        elif k == "stato":
            part, b = BNode(), BNode()
            out.add((s, URIRef(OBO + "BFO_0000051"), part)); out.add((part, RDF.type, URIRef(STATO_OF[num])))
            if num == "2000082":
                kind = g.value(s, URIRef(RHEO + "2000083"))
                if kind is not None and str(kind).lower() in KIND_CLASS and str(kind).lower() != "covariance":
                    out.add((part, RDF.type, URIRef(KIND_CLASS[str(kind).lower()])))
            out.add((part, URIRef(OBO + "OBI_0001938"), b)); out.add((b, RDF.type, URIRef(OBO + "OBI_0001931"))); out.add((b, URIRef(OBO + "OBI_0001937"), o))
        elif k == "stato-type":
            if num == "2000083":
                # merged into the coefficient part; a kind without a coefficient becomes a typed part of its own
                if g.value(s, URIRef(RHEO + "2000082")) is None and str(o).lower() != "covariance" or (str(o).lower() == "covariance" and g.value(s, URIRef(RHEO + "2000084")) is None):
                    part = BNode()
                    out.add((s, URIRef(OBO + "BFO_0000051"), part))
                    out.add((part, RDF.type, URIRef(KIND_CLASS.get(str(o).lower(), OBO + "STATO_0000142"))))
                continue
            part = BNode()
            out.add((s, URIRef(OBO + "BFO_0000051"), part)); out.add((part, RDF.type, URIRef(str(o))))
    return out


# ----------------------------------------------------------------------------------------------------- text conversion
TERM = re.compile(r'''\s*(?:"""(?:[^"\\]|\\.|"(?!""))*"""|"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')(?:\^\^\S+?(?=[\s;,.\]\)])|@[A-Za-z-]+)?'''
                  r'''|\s*<[^>\s]*>|\s*[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?|\s*(?:true|false)\b|\s*[A-Za-z_][\w-]*:[\w.-]*?(?=[\s;,\]\)]|\.\s)|\s*\[\s*\]''')


def parse_objects(s, i):
    """Object list starting at s[i]: returns (end, [object texts]). Objects are simple terms, separated by commas."""
    objs = []
    while True:
        m = TERM.match(s, i)
        if not m:
            raise ValueError("cannot read object at: %r" % s[i:i + 60])
        objs.append(m.group(0).strip())
        i = m.end()
        m2 = re.match(r"\s*,", s[i:])
        if m2:
            i += m2.end()
            continue
        return i, objs


def lit_parts(t):
    """(lexical, datatype text or None, is_plain) of a Turtle literal text, or None for a non-literal."""
    m = re.fullmatch(r'"((?:[^"\\]|\\.)*)"(\^\^(\S+))?(@[A-Za-z-]+)?', t)
    if not m:
        return None
    return m.group(1), m.group(3), m.group(3) is None and m.group(4) is None


def vs(obj):
    return "[ a obo:OBI_0001931 ; obo:OBI_0001937 %s ]" % obj


def anyuri_to_iri(obj):
    lp = lit_parts(obj)
    if lp:
        return "<%s>" % lp[0]
    return obj


def convert_statement(st):
    """Rewrite one Turtle statement (subject block)."""
    kind = None
    m = re.search(r"rheo:2000083\s+", st)
    if m:
        end, objs = parse_objects(st, m.end())
        kind = lit_parts(objs[0])[0]
        has_coef = re.search(r"rheo:2000082\s", st) is not None
        has_cov = re.search(r"rheo:2000084\s", st) is not None
        if (kind.lower() == "covariance" and has_cov) or (kind.lower() != "covariance" and has_coef):
            # drop the statement and its separator
            pre = st[:m.start()]
            post = st[end:]
            if re.match(r"\s*;", post):
                post = re.sub(r"^\s*;", "", post, count=1)
                st = pre.rstrip() + " " + post.lstrip() if not pre.rstrip().endswith(";") else pre + post.lstrip()
            else:
                st = re.sub(r";\s*$", "", pre.rstrip()) + post
        else:
            st = st[:m.start()] + "obo:BFO_0000051 [ a <%s> ]" % KIND_CLASS.get(kind.lower(), OBO + "STATO_0000142") + st[end:]
            kind = None
    out, i = [], 0
    for m in re.finditer(r"rheo:(2000\d{3}|3000\d{3})(?=\s)", st):
        if m.start() < i:
            continue
        num = m.group(1)
        if num not in CW or CW[num]["kind"] == "datatype":
            continue
        end, objs = parse_objects(st, m.end())
        k = CW[num]["kind"]
        out.append(st[i:m.start()])
        if k in ("prop", "dct"):
            pred = "rheop:" + CW[num]["local"] if k == "prop" else "dcterms:issued"
            new = []
            for ob in objs:
                lp = lit_parts(ob)
                if lp and lp[2]:
                    t = target_type(num, lp[0]) if k == "prop" else XSD.date
                    if t is not None:
                        ob = ob + "^^xsd:" + str(t).rsplit("#", 1)[1]
                new.append(ob)
            out.append(pred + " " + ", ".join(new))
        elif k == "vs":
            out.append("obo:OBI_0001938 " + ", ".join(vs(ob) for ob in objs))
        elif k == "stato":
            types = "obo:" + STATO_OF[num].rsplit("/", 1)[1]
            if num == "2000082" and kind and kind.lower() in KIND_CLASS and kind.lower() != "covariance":
                types += ", <%s>" % KIND_CLASS[kind.lower()]
            out.append("obo:BFO_0000051 " + ", ".join("[ a %s ; obo:OBI_0001938 %s ]" % (types, vs(ob)) for ob in objs))
        elif k == "stato-type":
            out.append("obo:BFO_0000051 " + ", ".join("[ a %s ]" % anyuri_to_iri(ob) for ob in objs))
        i = end
    out.append(st[i:])
    return "".join(out)


def split_statements(text):
    """Yield (chunk, is_statement) pieces; comments and blank lines are kept as non-statement chunks."""
    i, n, start = 0, len(text), 0
    pieces = []
    depth, in_str, q = 0, False, None
    while i < n:
        c = text[i]
        if in_str:
            if text.startswith('"""', i) and q == '"""':
                in_str = False; i += 3; continue
            if c == "\\":
                i += 2; continue
            if q != '"""' and c == q:
                in_str = False
            i += 1
            continue
        if text.startswith('"""', i):
            in_str, q = True, '"""'; i += 3; continue
        if c in "\"'":
            in_str, q = True, c; i += 1; continue
        if c == "<":
            j = text.find(">", i)
            i = j + 1; continue
        if c == "#":
            j = text.find("\n", i)
            j = n if j < 0 else j
            if text[start:i].strip() == "":
                pieces.append((text[start:j], False)); start = j; i = j; continue
            i = j; continue
        if c in "[(":
            depth += 1
        elif c in "])":
            depth -= 1
        elif c == "." and depth == 0 and (i + 1 == n or text[i + 1] in " \t\r\n"):
            pieces.append((text[start:i + 1], True)); start = i + 1
        i += 1
    if start < n:
        pieces.append((text[start:], False))
    return pieces


def ttl_convert(text):
    out = []
    for chunk, is_st in split_statements(text):
        if is_st and not chunk.strip().startswith("@prefix") and re.search(r"rheo:(2000\d{3})\s", chunk):
            out.append(convert_statement(chunk))
        else:
            out.append(chunk)
    t = "".join(out)
    t = add_prefix(t, "rheop", PROF, ttl=True)
    t = add_prefix(t, "obo", OBO, ttl=True)
    t = add_prefix(t, "xsd", "http://www.w3.org/2001/XMLSchema#", ttl=True)
    t = add_prefix(t, "dcterms", "http://purl.org/dc/terms/", ttl=True)
    return t


def add_prefix(t, p, iri, ttl):
    if ttl:
        if re.search(r"@prefix\s+%s:" % p, t):
            return t
        lines = t.split("\n")
        last = max([k for k, l in enumerate(lines) if l.startswith("@prefix")] or [-1])
        lines.insert(last + 1, "@prefix %-8s <%s> ." % (p + ":", iri))
        return "\n".join(lines)
    if re.search(r"PREFIX\s+%s:" % p, t):
        return t
    lines = t.split("\n")
    last = max([k for k, l in enumerate(lines) if l.strip().startswith("PREFIX")] or [-1])
    ind = re.match(r"\s*", lines[last]).group(0) if last >= 0 else ""
    lines.insert(last + 1, "%sPREFIX %s <%s>" % (ind, p + ":", iri))
    return "\n".join(lines)


# --------------------------------------------------------------------------------------------------- SPARQL conversion
VS_PATH = "obo:OBI_0001938/obo:OBI_0001937"
PART_PATH = "obo:BFO_0000051/obo:OBI_0001938/obo:OBI_0001937"


def sparql_convert(q, add_prefixes=True):
    """Token rewrite of a SPARQL query. Distribution family and correlation kind (RHEO_2000014, RHEO_2000083) are not
    handled here; a query that uses them is rewritten by hand."""
    def rep(m):
        num = m.group(1)
        if num not in CW or CW[num]["kind"] == "datatype":
            return m.group(0)
        k = CW[num]["kind"]
        if k == "prop":
            return "rheop:" + CW[num]["local"]
        if k == "dct":
            return "dcterms:issued"
        if k == "vs":
            return VS_PATH
        if k == "stato":
            return PART_PATH
        raise ValueError("hand rewrite needed for rheo:%s" % num)
    out = re.sub(r"rheo:(2000\d{3})(?![0-9])", rep, q)
    if add_prefixes and out != q:
        if "rheop:" in out:
            out = add_prefix(out, "rheop", PROF, ttl=False)
        if "obo:" in out:
            out = add_prefix(out, "obo", OBO, ttl=False)
        if "dcterms:" in out:
            out = add_prefix(out, "dcterms", "http://purl.org/dc/terms/", ttl=False)
    return out


def check_file(path, new_text):
    g0 = Graph(); g0.parse(path, format="turtle")
    want = graph_convert(g0)
    g1 = Graph(); g1.parse(data=new_text, format="turtle")
    return isomorphic(want, g1), len(want), len(g1)


if __name__ == "__main__":
    base = sys.argv[1]
    files = sorted(glob.glob(os.path.join(base, "examples", "*.ttl")) + glob.glob(os.path.join(base, "examples", "scenarios", "*.ttl")))
    ok = True
    for f in files:
        t = open(f, encoding="utf-8").read()
        if not re.search(r"rheo:2000\d{3}\s", t):
            print("unchanged", os.path.relpath(f, base)); continue
        new = ttl_convert(t)
        iso, n0, n1 = check_file(f, new)
        print(("OK " if iso else "MISMATCH ") + os.path.relpath(f, base), n0, n1)
        ok &= iso
        if iso and "--write" in sys.argv:
            open(f, "w", encoding="utf-8", newline="\n").write(new)
    for f in sorted(glob.glob(os.path.join(base, "cq", "*.rq")) + glob.glob(os.path.join(base, "ops", "*.rq"))):
        t = open(f, encoding="utf-8").read()
        if re.search(r"rheo:2000(014|083)", t):
            print("HAND", os.path.relpath(f, base)); continue
        new = sparql_convert(t)
        if new != t:
            print("query", os.path.relpath(f, base))
            if "--write" in sys.argv:
                open(f, "w", encoding="utf-8", newline="\n").write(new)
    print("ALL ISOMORPHIC" if ok else "SOME MISMATCH")
