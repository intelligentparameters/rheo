# -*- coding: utf-8 -*-
"""Audit round 2 fix (F5), one-off: rewrite the record rules (SHACL) from the obsolete RHEO data properties to the
application profile, using the crosswalk. SPARQL inside the rules goes through profile_convert.sparql_convert; property
paths outside SPARQL are rewritten here. The distribution family, the correlation kind and the date, duration and year
rules are rewritten by hand afterwards (recorded in the round 2 fix log)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile_convert as pc

def path_for(num, in_list):
    k = pc.CW[num]["kind"]
    if k == "prop":
        return "rheop:" + pc.CW[num]["local"]
    if k == "dct":
        return "dcterms:issued"
    if k == "vs":
        p = "obo:OBI_0001938 obo:OBI_0001937"
    elif k == "stato":
        p = "obo:BFO_0000051 obo:OBI_0001938 obo:OBI_0001937"
    else:
        return None
    return p if in_list else "( %s )" % p

def convert(text):
    parts = re.split(r'("""(?:.|\n)*?""")', text)
    out = []
    for i, seg in enumerate(parts):
        if i % 2 == 1:
            body = seg[3:-3]
            if re.search(r"rheo:2000(014|083)(?![0-9])", body):
                out.append(seg)   # by hand
            else:
                out.append('"""' + pc.sparql_convert(body) + '"""')
            continue
        # outside SPARQL: tokens in path lists, after sh:path, sh:targetSubjectsOf and comparisons
        res, pos = [], 0
        for m in re.finditer(r"rheo:(2000\d{3})(?![0-9])", seg):
            num = m.group(1)
            if num not in pc.CW:
                continue
            before = seg[max(0, m.start() - 200):m.start()]
            in_list = before.rfind("(") > before.rfind(")") and before.rfind("(") > before.rfind("sh:path") >= 0 and "sh:path" in before[before.rfind("(") - 12:before.rfind("(")]
            new = path_for(num, in_list)
            if new is None:
                continue
            res.append(seg[pos:m.start()]); res.append(new); pos = m.end()
        res.append(seg[pos:])
        out.append("".join(res))
    t = "".join(out)
    t = pc.add_prefix(t, "rheop", pc.PROF, ttl=True)
    t = pc.add_prefix(t, "obo", pc.OBO, ttl=True)
    return t

if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = open(f, encoding="utf-8").read()
        open(f, "w", encoding="utf-8", newline="\n").write(convert(t))
        print("converted", f)
