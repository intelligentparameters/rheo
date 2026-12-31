# RHEO application profile

The RHEO application profile holds the fields of the records that RHEO describes, such as amounts, units, dates, codes and labels, and the rules a complete record must meet. It is a set of SHACL shapes with its own small vocabulary. It is released with RHEO under the same licence (CC BY 4.0) but is not one of RHEO's OBO products.

Until version 0.5.1 these fields were data properties of the ontology (RHEO_2000001 to RHEO_2000092) with five pattern datatypes (RHEO_3000001 to RHEO_3000005). The curators decided on 22 November 2026 to move them out of the ontology, because OBO ontologies hold classes and relations, and OBO format drops data properties. The 76 data properties and the 5 datatypes were then taken out before the first release with OBO PURLs. `iri-map.tsv` names the successor of each, and each profile property names the former RHEO term it replaces with `dcterms:replaces`; that address is a reserved number and does not resolve.

## Files

| File | What it holds |
|---|---|
| `rheo-profile.ttl` | The record rules for RHEO (`rheo.owl`) and the profile vocabulary for its fields |
| `rheo-uncertainty-profile.ttl` | The record rules for the uncertainty module and the vocabulary for its fields |
| `rheo-rni-profile.ttl` | The record rules for the replacement, novation and innovation typology (`rheo-rni.owl`) and its one field |
| `crosswalk-0.5.1.tsv` | Every former RHEO data property and datatype, with the profile term or pattern that replaces it and its datatype |

The namespace of the profile terms and shapes is `http://purl.obolibrary.org/obo/rheo/profile#`, with the prefix `rheop`. Profile terms have readable names such as `rheop:priceYear`, not RHEO numbers, so they cannot be taken for ontology terms.

## How a record is written

- **Fields.** Most fields are profile properties, for example `rheop:currencyCode "GBP"` or `rheop:priceYear "2023/24"`.
- **The value of a data item.** The number an estimate, a record or a result holds is written with OBI, as the value of a value specification. The item has `obo:OBI_0001938` (has value specification) a node of type `obo:OBI_0001931` (scalar value specification), which has `obo:OBI_0001937` (has specified numeric value) with the number. This replaces has numeric value, has quantity and has count.
- **Standard errors, correlations and covariances.** These are parts (`obo:BFO_0000051`) of the uncertainty or correlation specification, typed with the STATO class (standard error of estimate STATO_0000562, correlation coefficient STATO_0000142, covariance STATO_0000301), each with its number in a value specification. A correlation coefficient part is also typed with its kind, Pearson's (STATO_0000280) or Spearman's rank (STATO_0000201) correlation coefficient.
- **Distribution family.** The family of a distribution is the type of a part of the uncertainty specification, for example a part of type STATO_0000177 (beta distribution). That part has no value specification, which tells it apart from a standard error part.
- **Dates, durations and years.** Dates are `xsd:date`, durations `xsd:duration` and calendar years `xsd:gYear`. A financial price year such as 2023/24 and the time horizon lifetime have no XSD type, so they stay plain strings checked by a pattern. The publication, release and notice dates use DCMI `dcterms:issued`. Since audit round 3 (10 December 2026) the general date rule (`rheop:DateValues`) accepts for `dcterms:issued` a typed full date (`xsd:date`), year and month (`xsd:gYearMonth`) or year (`xsd:gYear`), because DCMI says a date may be given at any level of granularity and, if the full date is unknown, as year and month or year alone. The rule applies to every resource in the data graph that has `dcterms:issued`, including resources of other ontologies validated with the profile. Untyped values, such as "1997" without a datatype, and dates that do not exist, such as 2026-02-30, are still rejected. The profile's own date fields (`rheop:observationDate`, `rheop:periodStart`, `rheop:periodEnd`, `rheop:effectiveDate`, `rheop:reviewDate`) still need a full `xsd:date`. The shapes for model versions, notices and evidence source documents still ask for a full date on `dcterms:issued`; whether an evidence source document may give only a year is open for the curators. `tests/profile-dates/` in the round 3 working folder holds the test of this rule.

An example with fictional values, a unit cost estimate with its standard error.

```turtle
ex:UC1 a obo:RHEO_0000014 ;
    obo:OBI_0001938 [ a obo:OBI_0001931 ; obo:OBI_0001937 3410.0 ] ;
    rheop:unitLabel "GBP per admission" ;
    rheop:currencyCode "GBP" ;
    rheop:priceYear "2024" ;
    obo:RHEO_1000006 ex:UNC_UC1 .
ex:UNC_UC1 a obo:RHEO_0000019 ;
    obo:BFO_0000051 [ a obo:STATO_0000562 ; obo:OBI_0001938 [ a obo:OBI_0001931 ; obo:OBI_0001937 120.0 ] ] .
```

The example shows only how the value and the standard error are written, so the record rules do not accept it as it stands. A complete unit cost estimate also says which kind of care process or resource it values, where it was obtained (an ISO 3166 code, or INT for several countries), how it was obtained or calculated, and which source or dataset it was taken from. The worked example in `tests-odk/examples/rheo-example-u017.ttl` has complete records.

## Validating records

Validate without inference, with the ontology added to the data graph, as `tests-odk/run_demo.py` does (pyshacl with `inference="none"` and the ontology as `ont_graph`). The subclass axioms of the ontology let targets and `sh:class` follow the class hierarchy.

## Converting older records

`tests-odk/src/profile_convert.py` converts Turtle records and SPARQL queries written with the 0.5.1 data properties to the profile, using `crosswalk-0.5.1.tsv`. It keeps comments and checks each converted file against the same conversion done on the RDF graph.

## Known limits

- A correlation specification that states both a coefficient and a covariance cannot be read by the plain path `obo:BFO_0000051/obo:OBI_0001938/obo:OBI_0001937`, which the record rules use for both. Such a record should give the type of the part as well.
- The kind and method fields (estimation method, valuation method, instrument, decision and others) are still text with controlled lists in the shapes. Classes for them are left for a later release.
- The messages of the record rules are those of the 0.5.0 rules, which the tests match word for word, so some of them still contain colons.
