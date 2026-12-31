# Building on RHEO

This page is for ontologies that import the Real Health Economics Ontology (RHEO) and use its terms. It was written after the first such test, OHEO 0.4.0, was built on RHEO 0.5.1 on 10 December 2026, using the build of 22 November 2026 (the files of 10 December 2026 differ from it only in annotations). It applies to RHEO 0.5.1 (release date 21 November 2026).

## Import RHEO by its version IRI

Import the main release by its version IRI, `http://purl.obolibrary.org/obo/rheo/releases/2026-11-21/rheo.owl`, so that a later RHEO release does not change your ontology without notice.

The RHEO PURLs do not resolve until the OBO Foundry has accepted RHEO and merged its PURL configuration (`src/metadata/rheo.yml`). Until then, keep a copy of `rheo.owl` in your repository and point the version IRI at it with an XML catalogue, as OHEO 0.4.0 does.

```xml
<catalog prefer="public" xmlns="urn:oasis:names:tc:entity:xmlns:xml:catalog">
  <uri name="http://purl.obolibrary.org/obo/rheo/releases/2026-11-21/rheo.owl" uri="imports/rheo-0.5.1.owl"/>
  <uri name="http://purl.obolibrary.org/obo/rheo.owl" uri="imports/rheo-0.5.1.owl"/>
</catalog>
```

ROBOT and Protege read such a catalogue (`--catalog catalog-v001.xml` in ROBOT). Refresh the local copy whenever RHEO is rebuilt. The version IRI stays the same until the release date is set at publication, so the copy is the only way to know which build was used. Record its SHA-256 beside the import.

`rheo.owl` holds every RHEO term, including the uncertainty module and the five classes of the RNI typology. If you load the imported ontologies yourself, use `rheo-base.owl`, which has RHEO's own axioms only.

## Move IRIs with iri-map.tsv

Releases up to 0.4.0 used IRIs of the form `https://healtheconomics.wiki/ontologies/rheo/RHEO_nnnnnnn`. From 0.5.1 every term has the OBO form `http://purl.obolibrary.org/obo/RHEO_nnnnnnn`, with the same number. `iri-map.tsv` lists every term with both forms, its label, its entity type, its status and, in the column `since_0.4.0`, what changed since 0.4.0. Replace every former IRI of a live term with its OBO IRI from that file. Terms with the status retired are in no release file; the next section says what to do with them.

## Replace retired terms with care

104 terms of earlier versions and drafts were taken out before the first release with OBO PURLs. They have the status retired in `iri-map.tsv`, which says what to use instead and why. A term withdrawn after that release will stay in RHEO as an obsolete term.

- Where the column `replaced_by` names a term, every use of the retired term falls under it. It means the same or, for emergency department attendance (RHEO_0000047), is broader. Such uses can be moved.
- Where the column `consider` names candidates, choose among them by meaning. None is a default. Eight terms that were narrowed in 0.5.1 name their successor this way, because the successor covers only part of what the old term covered; the column `note` says which uses fall outside it, and the CHANGELOG table "Terms with a new ID, and obsoletions" lists them. For example, the former clinical event (RHEO_0000003) names clinical event (RHEO_0000170), which leaves out death and disease progression, so an adverse event that can be fatal should not be moved to RHEO_0000170 without thought; life-death temporal boundary (UBERON_0035944) and state change process (RHEO_0000111) are also named in that column.
- All 77 data properties (RHEO_2000001 to RHEO_2000092) and the 5 datatypes (RHEO_3000001 to RHEO_3000005) are retired. One data property, is absorbing (RHEO_2000068), was withdrawn in 0.3.0. The other 76 and the datatypes were withdrawn in the audit round 2 fix, and their successors are fields of the RHEO application profile, described below.

## Record fields through the application profile

Amounts, units, dates, codes and labels are not RHEO terms. They are fields of the RHEO application profile in `profile/`, a set of SHACL shapes with its own small vocabulary (namespace `http://purl.obolibrary.org/obo/rheo/profile#`). `profile/crosswalk-0.5.1.tsv` maps each former data property and datatype to its successor. `tests-odk/src/profile_convert.py` converts Turtle data, SPARQL queries and SHACL shapes from the former properties to the profile, driven by the crosswalk. OHEO 0.4.0 converted its eleven uses this way without loss.

Validate records without inference, with the ontology added to the data graph, as `tests-odk/run_demo.py` does.

## Type your dates

The profile checks every `dcterms:issued` value in the data graph, including values on resources of your own ontology. A full date must be typed `xsd:date`. Since audit round 3 a year and month may be typed `xsd:gYearMonth` and a year `xsd:gYear`. An untyped value such as "1997" fails the check, and so does a date that does not exist. The profile's own date fields still need a full `xsd:date`.

## Record a prevalence

RHEO uses the STATO term prevalence (STATO_0000412) and has none of its own. When an evaluation uses a prevalence as an input, give the record both types, so that it says what the number is and also meets the RHEO rules for an estimate.

```turtle
ex:prevalence_1 a obo:STATO_0000412 , obo:RHEO_0000011 ;
    rdfs:label "Share of adults with symptoms who have the condition"@en ;
    obo:OBI_0001938 [ a obo:OBI_0001931 ; obo:OBI_0001937 0.20 ] ;
    rheop:unitLabel "proportion of people" ;
    obo:RHEO_1000001 ex:adults_with_symptoms ;
    rheop:jurisdictionCode "GB" ;
    obo:RHEO_1000025 ex:source_1 ;
    rheop:sourceLocation "Table 1" ;
    rheop:estimationMethod "Share of people with a positive reference test" .
```

## Do not declare RHEO terms again

Use RHEO terms and the terms RHEO imports by their own IRIs, and do not add your own labels, definitions or other annotations to them in your file. A second declaration with different annotations gives a term two labels or two definitions when the files are merged. Ask on the RHEO issue tracker for a change instead.

## RO disjointness axioms left out of the RO module

RHEO's RO import module leaves out the disjointness axioms that RO asserts between a BFO class and an anonymous class, for example continuant (BFO_0000002) disjoint with part of (BFO_0000050) some occurrent (BFO_0000003). With them, HermiT finds two classes of the STATO import unsatisfiable, Bayesian model selection (STATO_0000143) and Bayes factor (STATO_0000266), because STATO says that Bayesian model selection, a process, has part (BFO_0000051) some Bayes factor, an information content entity. RHEO uses neither class; they come into the STATO module through the axioms of model fitting (STATO_0000218). The step is the SPARQL update `src/sparql/rheo-drop-ro-bfo-disjointness.ru`, run when the RO module is built. An ontology that imports `rheo.owl` together with the full RO will find the two STATO classes unsatisfiable, and without the axioms a reasoner does not catch the same kind of error in RHEO's own part relations. The STATO axiom is to be reported to STATO.

## PROV-O only as mappings

RHEO keeps PROV-O links as rows of `mappings/rheo-obo.sssom.tsv`, not as parents, because PROV-O is not an OBO ontology. An ontology that uses a PROV-O term as a parent must declare it, and should consider whether a mapping is enough.

## Where to ask

Questions and requests go to the RHEO issue tracker, https://github.com/intelligentparameters/rheo/issues.
