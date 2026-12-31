![Build Status](https://github.com/intelligentparameters/rheo/actions/workflows/qc.yml/badge.svg)

# Real Health Economics Ontology

RHEO is an ontology of what is counted, valued and modelled when health and social care are costed and economically evaluated.

Version 0.5.1, dated 21 November 2026, is a draft for review and has not been released yet. The latest published release is 0.4.0 (https://doi.org/10.5281/zenodo.24057151). Status: alpha (pre-1.0). Terms, definitions and mappings may still change, and the OBO PURLs below do not resolve yet. Comments are welcome on the issue tracker.

## Description

RHEO represents what is counted, valued and modelled when health and social care are costed and economically evaluated. It covers the care processes and resources that are counted, with the roles, settings and workforce involved; resource use, costing, prices, payment mechanisms, claims and payments; the directives that decide what is paid for (tariffs, price agreements, health technology assessment recommendations, funding rules, budgets and benefit packages); records of health states, transitions and outcome valuation (utility, quality-adjusted life year and disability-adjusted life year records); and the chain of provenance from records through estimates and modelling assumptions to the parameters, runs and results of economic models.

It also holds the things that economic evaluations count or model beside costs, namely greenhouse gas emissions attributed to care, descriptions of uncertainty about estimates, health-related behaviour, infection transmission, death and clinical events. [docs/scope.md](docs/scope.md) says why each is in scope.

RHEO is built on BFO 2020 (ISO/IEC 21838-2) and reuses terms of other OBO ontologies by their own IRIs, health care encounters from OGMS, roles, income and financial transactions from OMRSE, information entities from IAO, data transformations and study designs from OBI, planned processes from COB, statistical estimates from STATO, drug dispensing from PDRO and transmission from TRANS. Where a term belongs in one of those ontologies, RHEO asks for it there rather than keep its own.

Out of scope are diseases and clinical findings, drugs and devices as such (medicinal product is held only as a resource that is used and paid for), general statistical methods, record fields such as amounts, dates and codes, which are held in the RHEO application profile, and the descriptive vocabulary of health economics, which is held in the Health Economics Ontology (HEO), a SKOS concept scheme that is not proposed to the OBO Foundry. RHEO links to HEO concepts and to terms of other ontologies are published as two SSSOM mapping files.

The intended users are health technology assessment analysts, health economists who build or check economic models, and data services that hold costing, payment and resource-use data.

[docs/scope.md](docs/scope.md) gives the scope in full, the modelling principles, why RHEO is built on BFO, and a table of where RHEO terms sit close to terms of OGMS, OMRSE, OBI and IAO. [docs/worked-example.md](docs/worked-example.md) follows one fictional chain from a source document through estimates to a model result, and [docs/building-on-rheo.md](docs/building-on-rheo.md) is for ontologies that import RHEO.

## Who made it

Darrin Baines (ORCID [0000-0001-9502-4678](https://orcid.org/0000-0001-9502-4678)) and Michelle Ashley (ORCID [0009-0006-0231-3731](https://orcid.org/0009-0006-0231-3731)). Publisher Intelligent Parameters Ltd. RHEO is developed alongside HealthEconomics.wiki (https://healtheconomics.wiki).

## Contact and requests

The contact person is Dr Darrin Baines, and the alternate contact is Michelle Ashley. Questions, problems and requests for new or changed terms go to the issue tracker, https://github.com/intelligentparameters/rheo/issues. [CONTRIBUTING.md](CONTRIBUTING.md) says how to ask for a term and how changes are made.

## Files

The release files are at the root of this repository, as the Ontology Development Kit (ODK) places them.

| File | What it is | PURL |
|---|---|---|
| `rheo.owl` | The main release, in RDF/XML. Every RHEO term except the five classes of the replacement, novation and innovation (RNI) typology, including the uncertainty module, with the parts of the imported ontologies that RHEO uses. It opens on its own. | http://purl.obolibrary.org/obo/rheo.owl |
| `rheo.obo`, `rheo.json` | The main release in OBO format and OBO Graphs JSON. OBO format cannot hold most OWL axioms other than subclass and relation axioms, so it leaves them out. | http://purl.obolibrary.org/obo/rheo.obo, http://purl.obolibrary.org/obo/rheo.json |
| `rheo-base.owl`, `.obo`, `.json` | RHEO's own axioms only, without the terms of other ontologies (the ODK base file). For users who load the imported ontologies themselves. | http://purl.obolibrary.org/obo/rheo/rheo-base.owl (and .obo, .json) |
| `rheo-core.owl`, `.obo`, `.json` | The lean core: 147 RHEO terms, without the RNI typology and the uncertainty module, with the imported terms they use. Built as a ROBOT module of the edit file and the import modules, seeded with `src/ontology/rheo-core-terms.txt`. | http://purl.obolibrary.org/obo/rheo/rheo-core.owl (and .obo, .json) |
| `rheo-rni.owl`, `.obo`, `.json` | The replacement, novation and innovation (RNI) typology of recorded state transitions, as its own product. It imports `rheo.owl` by its version IRI and adds five classes. Term browsers show the RNI classes only if they load `rheo-rni.owl` as well as `rheo.owl`. | http://purl.obolibrary.org/obo/rheo/rheo-rni.owl (and .obo, .json) |
| `profile/` | The RHEO application profile, a set of SHACL shapes with its own small vocabulary for the fields of records (amounts, units, dates, codes and labels), with `profile/crosswalk-0.5.1.tsv` from the former data properties and datatypes to the profile terms. Released with RHEO under the same licence, but not one of its OBO products. | http://purl.obolibrary.org/obo/rheo/profile (folder) and http://purl.obolibrary.org/obo/rheo/profile/rheo-profile.ttl; namespace http://purl.obolibrary.org/obo/rheo/profile# |
| `mappings/rheo-heo.sssom.tsv` | SSSOM mappings from RHEO terms to HEO concepts. Each row names its object source, HEO 2.0.1 or, for the 20 rows to 16 concept pages that are not in HEO 2.0.1, the wiki concept page with the version read. | http://purl.obolibrary.org/obo/rheo/mappings/rheo-heo.sssom.tsv |
| `mappings/rheo-obo.sssom.tsv` | SSSOM mappings from RHEO terms to terms of OBO ontologies and NCIT, for the terms RHEO does not reuse as parents. | http://purl.obolibrary.org/obo/rheo/mappings/rheo-obo.sssom.tsv |
| `iri-map.tsv` | Every RHEO term with its OBO PURL, its former healtheconomics.wiki IRI, label, entity type and status (live or retired). For a retired term it also gives the term that replaces it or the terms to consider, and the reason. Retired terms are in no release file, so their PURLs do not resolve. | not given a PURL |

The editors' file is [src/ontology/rheo-edit.owl](src/ontology/rheo-edit.owl), which imports the uncertainty module in `src/ontology/components/`. The RNI typology is edited in [src/ontology/rheo-rni-edit.owl](src/ontology/rheo-rni-edit.owl), which imports the main release. Do not edit the release files.

The PURLs above work only after the OBO Foundry has accepted RHEO and merged its PURL configuration (`src/metadata/rheo.yml`). Until then, the files are available from this repository.

Both mapping files, as they are now, passed `sssom validate` in ODK 1.6.1 on 27 December 2026. On 22 November 2026 both converted to JSON and RDF with sssom-py 0.4.18 (the version in ODK 1.6.1), but conversion to OWL fails in that version with an error about a float value. Tests on copies showed that it happens when a set mixes values in its subject_source or object_source column, which both files do on purpose (reused relations and imported classes in the HEO set, other ontologies in the OBO set). It looks like a fault in sssom-py rather than in the files, and it has not yet been tried with a newer sssom-py.

## Counts

Counted from the edit files on 22 November 2026, after the audit round 2 fix, and checked again by script on 10 December 2026 after audit round 3, which added and removed no term (release date unchanged, 21 November 2026), and again on 30 December 2026, when the 103 obsolete terms were taken out before the first OBO release (issue 4). Update this table, and nothing else, when the counts change; the other documents refer to it.

| Entity type | In the release | Retired before it (in `iri-map.tsv` only) | Numbers issued |
|---|---|---|---|
| Classes | 136 | 18 | 154 |
| Object properties | 103 | 2 | 105 |
| Data properties | 0 | 77 | 77 |
| Datatypes | 0 | 5 | 5 |
| Annotation properties | 0 | 1 | 1 |
| **All RHEO terms** | **239** | **103** | **342** |
| of which in `rheo.owl` and `rheo-base.owl` | 234 | 0 | 234 |
| of which only in `rheo-rni.owl` (the RNI classes) | 5 | 0 | 5 |
| Lean core `rheo-core.owl` (147 RHEO terms; its seed list also names OGMS_0000100 and PDRO_0000100) | 147 | 0 | 147 |

### Mapping coverage

| Mapping file | Rows | What it covers |
|---|---|---|
| `rheo-heo.sssom.tsv` | 301 | All 136 live classes have at least one row. The rows reach 210 concept pages (194 in HEO 2.0.1 and 16 that are not in it) and 1 HEO property, through 2 relation rows. Predicates: relatedMatch 149, closeMatch 57, IAO:0000136 is about 40, narrowMatch 39, broadMatch 16. |
| `rheo-obo.sssom.tsv` | 73 | 51 live classes and 9 relations, mapped to 69 terms in 18 ontologies and vocabularies (ADDICTO, APOLLO_SV, BCIO, CMEO, DRON, FBcv, GEO, GSSO, NCIT, OBI, OGMS, OMIT, OMRSE, OPMI, STATO, TXPO, XAO, prov). |

Since the audit round 2 fix, record fields (amounts, units, dates, codes and labels) are no longer data properties of the ontology. For the 76 data properties withdrawn in the audit round 2 fix and the 5 datatypes, `iri-map.tsv` and `profile/crosswalk-0.5.1.tsv` name the successor in the RHEO application profile in `profile/`; one more data property, is absorbing (RHEO_2000068), was withdrawn in 0.3.0, which makes the 77 of the table. Eleven terms whose meaning changed since 0.4.0 have new IDs, and their 0.4.0 IDs are retired (CHANGELOG.md, "Changes of meaning since 0.4.0").

## Versions and identifiers

- Releases are numbered MAJOR.MINOR.PATCH and carry the number in `owl:versionInfo`. The version IRI carries the release date instead, as ODK and most OBO ontologies do, and the OBO format files carry the same date as their data-version. So the OWL files give the number and the date, and the OBO files give the date. The curators chose this on 20 November 2026 because RHEO is cited by its number (in the citation, `CITATION.cff` and Zenodo) while OBO tools find releases by date; both identify the same release, and CHANGELOG.md gives the date of each number.
- Each release has a dated version IRI of the form `http://purl.obolibrary.org/obo/rheo/releases/YYYY-MM-DD/<file>`. For 0.5.1 this is `http://purl.obolibrary.org/obo/rheo/releases/2026-11-21/rheo.owl`.
- Each release is tagged in this repository as `vYYYY-MM-DD` (for 0.5.1, `v2026-11-21`). The PURL configuration sends the version IRI to the file at that tag, so a version IRI resolves only once its tag exists.
- Term IRIs have the form `http://purl.obolibrary.org/obo/RHEO_nnnnnnn`. The identifier policy, with the blocks by entity type, is in [docs/id-policy.md](docs/id-policy.md).
- Releases up to 0.4.0 used IRIs of the form `https://healtheconomics.wiki/ontologies/rheo/RHEO_nnnnnnn`. 0.5.1 is the first release with OBO PURLs; the numbers did not change. `iri-map.tsv` gives both forms. A term whose meaning changed after 0.4.0 has a new ID in 0.5.1, and its 0.4.0 ID is retired; `iri-map.tsv` marks these terms in its column `since_0.4.0` and points to the new one, and CHANGELOG.md lists them. Terms added in 0.5.0 or 0.5.1 were never published under the older form, and the column gives it only for completeness.
- Version 0.5.0 was prepared in November 2026 but was not published as a file release, so there is no 0.5.0 file to download. The last published release before 0.5.1 is 0.4.0, which is on Zenodo and in the repository https://github.com/intelligentparameters/healtheconomics-ontologies (folder `rheo/0.4.0`). [CHANGELOG.md](CHANGELOG.md) records the changes.

## Versioning and deprecation

- Before version 1.0, terms, definitions and mappings may change between minor versions. From version 1.0, a change of meaning of an existing term needs a new major or minor version, and the changelog names every such change.
- The rules below apply from the first release with OBO PURLs. The 103 terms that were withdrawn before it (issue 4) are not in the release files, because none of them was ever released with an OBO PURL. `iri-map.tsv` keeps their history, and their numbers are reserved.
- From that release on, a term's IRI is never deleted or reused. A term that is withdrawn is made obsolete in the OBO way: it keeps its IRI, is marked `owl:deprecated true`, has "obsolete " in front of its label and "OBSOLETE." in front of its definition, gives its reason with IAO_0000231 (has obsolescence reason) and keeps no logical axioms.
- An obsolete term names its successor with IAO_0100001 (term replaced by) only when every use of the obsolete term falls under the successor, that is when the successor means the same or is broader. Otherwise, for example when the successor is narrower, it names candidates with `oboInOwl:consider`, or its editor note says that there is no replacement.
- Obsolete terms stay in every later release.
- Obsoletions and changes of meaning are announced as described under "Announcements" before the release that makes them.

## Announcements

New releases, obsoletions and changes of meaning are announced on the issue tracker, https://github.com/intelligentparameters/rheo/issues, and on the obo-discuss mailing list. Users who want to follow RHEO can also watch this repository's releases on GitHub.

## Maintenance

Intelligent Parameters Ltd will maintain RHEO for at least three years from this release, that is, until at least November 2029. During that time the curators answer issues on the tracker and keep the release files available at their PURLs. They aim to reply to every new issue within 5 working days.

## Users

RHEO has no users outside its authoring group yet. HealthEconomics.wiki, run by the same authors, shows RHEO terms on its own pages; that is not counted as an outside use. If you use RHEO, please say so on the issue tracker.

Five other ontologies by the same authors use RHEO terms, and they are same-author users, not outside ones. They are OHEO (outcomes), HETO (tasks in health economics work), HEAO (how quantities are turned into values), HEMO (formulas and the mathematics of models) and HEIRO (institutions and rules), all published in the GitHub repository intelligentparameters/healtheconomics-ontologies. Their current releases refer to RHEO 0.4.0 by its healtheconomics.wiki IRIs. OHEO 0.4.0 was built and checked on RHEO 0.5.1 on 10 December 2026 as the first test of this release, using the build of 22 November 2026 (the files of 10 December 2026 differ from it only in annotations); it is not released yet. [docs/building-on-rheo.md](docs/building-on-rheo.md) says how an ontology imports RHEO before its PURLs resolve. The plan for moving them is that each one's next release replaces every RHEO IRI with its OBO PURL, using `iri-map.tsv`, moves any use of a term that was retired before 0.5.1 to the term that replaces it, and imports RHEO by its PURL. Until those releases, the old term addresses on HealthEconomics.wiki are to forward to the PURLs once RHEO is registered.

## Building

RHEO is built with the ODK (image `obolibrary/odkfull:v1.6.1`). From `src/ontology`, `sh run.sh make test` checks the edit file, `sh run.sh make built_checks IMP=false PAT=false MIR=false` builds `rheo.owl` and `rheo-rni.owl` from it and checks them with HermiT and the full ROBOT report, `sh run.sh make prepare_release` builds the release files and `sh run.sh make release_checks` checks them. The standard ODK workflows are described in [docs/odk-workflows](docs/odk-workflows/index.md).

## How to cite

Baines D, Ashley M. Real Health Economics Ontology, version 0.5.1. Intelligent Parameters Ltd; 2026. http://purl.obolibrary.org/obo/rheo.owl. Licence CC BY 4.0.

This is the same text as `dcterms:bibliographicCitation` in the release header. The Zenodo DOI for version 0.5.1 will be added when it is released. [CITATION.cff](CITATION.cff) holds the citation details, and [docs/cite.md](docs/cite.md) says more.

## Licence

Copyright 2026 Intelligent Parameters Ltd. The authors are Darrin Baines and Michelle Ashley. The files are published under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). Anyone may share and adapt them for any purpose, as long as they give credit. [LICENSE](LICENSE) holds the legal code of the licence, word for word.

## Code of conduct

RHEO follows the OBO Foundry code of conduct. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Acknowledgements

This ontology repository was created using the [Ontology Development Kit (ODK)](https://github.com/INCATools/ontology-development-kit).
