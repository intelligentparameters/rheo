# RHEO. Removes labels and definitions in languages other than English from an import module. RHEO is in English, and a
# term with a label or definition in two languages fails the ROBOT report (multiple_labels, multiple_definitions).
# PDRO gives both in English and French. Values without a language tag are kept.
# Used by the pdro_import.owl rule in src/ontology/rheo.Makefile.
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX IAO: <http://purl.obolibrary.org/obo/IAO_>
DELETE { ?s ?p ?v . }
WHERE {
  VALUES ?p { rdfs:label IAO:0000115 }
  ?s ?p ?v .
  FILTER(LANG(?v) != "" && !LANGMATCHES(LANG(?v), "en"))
}
