# RHEO (ODK setup, phase 2). Removes from the RO import module the disjointness axioms that RO asserts between a BFO
# class and an anonymous class expression, for example continuant disjoint with ('part of' some occurrent).
# 0.5.0 took the axioms of BFO classes from BFO 2020 only; with these RO axioms HermiT finds two STATO classes
# (STATO_0000143, STATO_0000266) unsatisfiable. Used by the ro_import.owl rule in src/ontology/rheo.Makefile.
PREFIX owl: <http://www.w3.org/2002/07/owl#>
DELETE { ?c owl:disjointWith ?r . ?r ?p ?o . }
WHERE {
  ?c owl:disjointWith ?r .
  FILTER(isBlank(?r))
  FILTER(STRSTARTS(STR(?c), "http://purl.obolibrary.org/obo/BFO_"))
  ?r ?p ?o .
}
