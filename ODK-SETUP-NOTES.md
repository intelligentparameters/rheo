# RHEO in the OBO Ontology Development Kit (ODK), setup notes

Phases 1 and 2, done on 20 and 21 November 2026 with the image obolibrary/odkfull:v1.6.1 (ROBOT 1.9.10 inside it). This folder is a separate copy for the OBO Foundry new ontology request. Nothing in `rheo-v0.5.0-draft` or `rheo-0.5.0-obo-submission` was changed; both were only read. No git repository was made, nothing was committed or pushed, no remote was added and nothing was signed in to. (Phase 2 used no email address; since the decision of 21 November 2026 the contact's address is in `src/metadata/rheo.md` only.)

## Current state (10 December 2026, after audit round 3)

Sections 0 to 9 below are the record of the set-up in phases 1 and 2 (20 and 21 November 2026). They are kept as a history and are not updated; where they differ, this section, the sections after section 9 and `CHANGELOG.md` give the current state. The item-by-item records of the audits are kept with the curators' audit records, outside this repository.

- **Counts.** The table in README.md is the reference. 239 RHEO terms since 30 December 2026, when 103 obsolete terms were taken out (342 until then). `rheo.owl` and `rheo-base.owl` both hold all of them since the same day (issue 3). The mapping sets have 301 rows (`rheo-heo`) and 73 rows (`rheo-obo`).
- **Products.** `rheo.owl` and `rheo-base.owl`, each in OWL, OBO and JSON, the two mapping sets and the application profile in `profile/`. Version IRIs are `.../releases/2026-11-21/<file>` for the files here; the date is given when the release is built (see the last section). `owl:priorVersion` names the 0.4.0 version IRI, https://healtheconomics.wiki/ontologies/rheo/0.4.0/rheo.owl (audit round 2, E6; the earlier statement that no earlier release exists as an OWL file was wrong).
- **Imports.** As in `src/ontology/imports/SOURCES.tsv`. VO was dropped and PDRO added in the audit round 2 fix. The PDRO module was first written by hand from its OLS4 record; since 27 December 2026 it is built from the pinned file (see the last section), so `make refresh-imports` runs from start to end. UBERON was added on 30 December 2026 (see the last section).
- **Checks.** On 10 December 2026 the release was rebuilt and checked without the ODK image, because Docker was not available, using ROBOT 1.9.11 on Java 25 with the ODK recipes copied from the Makefiles. A rebuild of the unchanged files first gave products identical to those of 22 November 2026, which shows that the copied recipes match. After the audit round 3 changes: the SPARQL checks and ROBOT report on the edit file passed with no violations; every OWL product is in the OWL 2 DL profile, as is the OWL converted from each OBO product; ELK and HermiT on every product found them consistent with no unsatisfiable class; the ROBOT reports have no errors and no warning on a RHEO term apart from the RNI parent class; ROBOT diff against the products of 22 November 2026 shows annotation changes only. The fixes made after the independent review of round 3 on the same day changed annotations, the mapping sets, the documents and `.gitignore` only, and every check in this paragraph was run again on the rebuilt files. The SPARQL exports in `src/ontology/reports/` were written again from the edit file on 10 December 2026 with the queries of the ODK Makefile (SPARQL_EXPORTS). Python checks replaced the tools that need ODK: identifier ranges, term text, the structure of both mapping sets, the PURL rules and the profile date rule all passed. Not run in round 3: sssom validate, tsvalid and the sssom conversions (no sssom-py, Docker off), ODK validate_idranges (replaced by a Python check), make test and the release in the ODK image, the OBO Dashboard and the GitHub workflow. These must be run in ODK before the release is tagged.
- **Demonstration.** On 30 December 2026, after the 103 obsolete terms were taken out, the demonstration passed 260 of 260 checks. On 10 December 2026, after audit round 3, the demonstration passed 259 of 259 checks, with the round 3 mapping set in the harness and the type records written from a catalogue that adds the concept pages read from the live API that day.
- **Contact.** The OBO contact is Darrin Baines (ORCID 0000-0001-9502-4678), with Michelle Ashley as the alternate contact. The contact address is given in `src/metadata/rheo.md`, as the registry requires.
- **Repository.** https://github.com/intelligentparameters/rheo. 0.5.1 is here for review and has not been tagged or released.
- **Decisions of 22 November 2026.** Inpatient stay reuses OGMS_0000100; unread textbook sources are replaced by open sources that were read; terms whose meaning changed since 0.4.0 have new IDs and the old IDs are obsolete (taken out on 30 December 2026), to be announced at least 7 days before the release date is set; data properties moved to the application profile. See `CHANGELOG.md`.
- **Scripts.** The set-up and audit scripts named below (`setup/`) are working files and are not in this repository. The ODK image is `obolibrary/odkfull:v1.6.1`, run with `-e TODAY=2026-11-21`.

## 0. Result in short

- The ODK build works end to end: import modules from the pinned sources, `make test_fast`, `make validate_mappings` and `make prepare_release_fast` all pass.
- The release has `rheo.owl` (ODK full, the primary product), `rheo-base.owl`, `rheo-full.owl`, `rheo-simple.owl` and the lean core `rheo-core.owl` (99 terms), each in OWL, OBO and JSON, plus `mappings/rheo-heo.sssom.tsv` and `mappings/rheo-obo.sssom.tsv`, all at the repository root as ODK puts them.
- RHEO's own content is the same as the 0.5.0 OBO submission copy: 322 terms (314 live, 8 obsolete) in full and base, 99 in the lean core, and no RHEO axiom differs, apart from the five datatype definitions now carried by the base file (section 4).
- Every product is in the OWL 2 DL profile, ELK and HermiT find each consistent with no unsatisfiable class, and the ROBOT report (OBO profile) finds 0 errors in each.
- The 0.5.0 demonstration (258 checks) run against the ODK files passes 256. The two failures are layout or import differences, not content (section 6).

## 1. What was done

### Phase 1 (20 November)

1. Read the 0.5.0 draft (README, CHANGELOG, LICENSE, `imports/SOURCES.tsv`, term lists, catalogue, file headers, `src/make_obo_submission.py`, the import part of `src/build_0_5_0.py`), the obook guide "Migrating to ODK", the ODK project schema page, and the ODK 1.6.1 code in the image (`/tools/odk.py`, `/tools/templates`), which was taken as the reference where the docs differ.
2. Wrote `rheo-odk.yaml` and seeded the repository into this folder with `odk.py seed -g` (skipgit: no git command, no first build, no download).
3. Made `src/ontology/rheo-edit.owl` (functional syntax, ontology IRI `http://purl.obolibrary.org/obo/rheo.owl`) from `rheo.ttl`, and `src/ontology/components/rheo-rni.owl` and `rheo-uncertainty.owl` from the two modules, with every RHEO IRI rewritten to `http://purl.obolibrary.org/obo/RHEO_nnnnnnn` exactly as `make_obo_submission.py` does (`setup/odk_make_edit.py`, then ROBOT convert).
4. Copied the term lists and the SSSOM files of the submission copy, and wrote the custom import rules in `src/ontology/rheo.Makefile`.

### Phase 2 (20 and 21 November)

1. Applied the curators' decisions of 20 November: OMO added as an import (ODK `mirror` module); OBO date-based version IRIs with `owl:versionInfo 0.5.1` (`RHEO_VERSION_INFO` in `rheo.Makefile`); the OBO format export kept; contact email left blank and the GitHub organisation left as the placeholder; both products set up (ODK full as `rheo.owl`, the lean core as the custom artefact `rheo-core.owl`); the five datatype definitions added to the base file. In the edit file header `owl:priorVersion` now names the 0.5.0 release (`https://healtheconomics.wiki/ontologies/rheo/0.5.0/rheo.owl`) and the citation says version 0.5.1.
2. Downloaded the 12 sources once (95 MB) into `src/ontology/tmp/sources/` from the pinned PURLs (and the GitHub release file for taxslim), checked them against `imports/SOURCES.tsv` (section 3.1), and built ODK's mirrors from those files with the exact recipes the ODK Makefile prints, so nothing was downloaded twice (`setup/phase2_fetch.sh`, `setup/phase2_mirrors.sh`). A normal `make refresh-imports` does both steps in one.
3. Built the import modules (`make no-mirror-refresh-imports`), compared each with the 0.5.0 module (`setup/phase2_compare_imports.py`, `setup/phase2_check_seeds.py`), and corrected the configuration until every module was a close match (section 3.2).
4. Ran `make test_fast`, `make validate_mappings` and `make prepare_release_fast` (`setup/phase2_test.sh`, `setup/phase2_release.sh`). The non-fast targets were not used because they re-download every source.
5. Compared the release with the 0.5.0 OBO submission copy and ran the DL profile, ELK, HermiT and a full ROBOT report on every product (`setup/phase2_diff.sh`, `setup/phase2_count_release.py`).
6. Ran the 0.5.0 demonstration on a copy of the tests that reads the ODK files (`setup/phase2_tests_src.sh`, `setup/phase2_prepare_tests.py`, `tests-odk/run_demo.py`).

One `docker` make ran at a time. All logs and intermediate outputs are in `src/ontology/tmp/` (ignored by ODK's `.gitignore`); `setup/phase2_all.sh` reruns the whole of steps 3 to 6 from the existing mirrors.

## 2. Configuration (rheo-odk.yaml) and why

### 2.1 Project

| Key | Value | Why |
|---|---|---|
| id, title, description, license | rheo; Real Health Economics Ontology; first README paragraph, shortened; CC BY 4.0 | As asked. The full description stays in the edit file header. |
| uribase, repo, github_org | http://purl.obolibrary.org/obo; rheo; intelligentparameters | The organisation intelligentparameters was decided on 21 November 2026, and the repository was created on 22 November 2026. |
| creators | the two ORCID IRIs | ODK 1.6.1 types a person as a string. `contact` is not set, because ODK's template wants an email for it. |
| edit_format, import_component_format | owl (functional syntax); ofn | ODK recommendation. |
| namespaces | http://purl.obolibrary.org/obo/RHEO_ | Base artefact and report know RHEO's own terms. |
| release_artefacts, primary_release | base, full, simple, custom-rheo-core; full | Both products (decision of 20 November). `rheo.owl` is full; `rheo-core.owl` is the lean core. |
| export_formats | owl, obo, json | OBO standard set; OBO format kept (decision). |
| reasoner, release_use_reasoner, allow_equivalents | ELK; true; asserted-only | ODK defaults; RHEO has no equivalent classes. HermiT is run as an extra check. |
| robot_relax_options | --include-subclass-of false | Phase 2: with the default (true), ROBOT 1.9.10 `relax` turned "model result SubClassOf produced by run max 1" into "SubClassOf produced by run some Thing", which the ontology does not entail. RHEO has no equivalence axioms, so relax now changes nothing. |
| robot_java_args | -Xmx6G | Same as 0.5.0. Docker Desktop has 8 GB. |
| ci, workflows, documentation, release_diff, create_obo_metadata | github_actions; docs, qc; mkdocs; false; true | ODK defaults. release_diff needs a previous release at the PURL. |
| use_mappings | true | Phase 2: without it ODK 1.6.1 generates no SSSOM rules (no `MAPPINGDIR`, no `validate_mappings`), and `prepare_release` fails. |

### 2.2 QC (robot_report)

`fail_on: ERROR`, `use_labels: true`, `use_base_iris: true`, standard OBO profile, `report_on: [edit]`, `ensure_owl2dl_profile: true`, the five default SPARQL checks and the default exports. `illegal-date` (not a default) was tried and dropped at first, because it wants `dcterms:created` typed `xsd:date`, while the 0.5.0 tests allowed `xsd:date` only on `dcterms:issued` and `dcterms:modified`. Since audit round 1 the header types `dcterms:created` as `xsd:date` and the check runs.

### 2.3 Imports

Group settings: `module_type: slme`, `module_type_slme: BOT`, `slme_individuals: exclude`, `scan_signature: false`, `strip_annotation_properties: true`, and `annotation_properties` set to the properties RHEO itself uses (rdfs:label, IAO_0000115, OMO_0002000, IAO_0000112, IAO_0000116 to IAO_0000119, IAO_0000231, IAO_0100001, oboInOwl hasExactSynonym, hasRelatedSynonym, hasDbXref, hasSynonymType, rdfs:comment). Phase 2 changed three of these from phase 1, each after a module comparison:

- `slme_individuals: exclude` (was include). The 0.5.0 extracts used `--individuals exclude`. With include, OBI, OMRSE and VO pulled in hundreds of named individuals and the classes around them (OBI 313 labelled entities instead of 58).
- `scan_signature: false` (was true). Seeds now come from the `*_terms.txt` lists only, as in 0.5.0. A consequence for editors: a new external term must be added to its term list; declaring it in Protege is not enough.
- `oboInOwl:hasDbXref` and `oboInOwl:hasSynonymType` added. Removing an annotation property also removes every assertion it annotates; TRANS_0000000 lost its definition (whose source is given with hasDbXref) until they were kept.

| Module | ODK type | Source (pinned) | Notes |
|---|---|---|---|
| omo | mirror (whole) in phase 2; SLME BOT since audit round 1 | http://purl.obolibrary.org/obo/omo.owl (release 2026-09-25); since audit round 1 the versioned PURL .../omo/releases/2026-09-25/omo.owl | New in phase 2 (decision). See the current-state section. |
| bfo | custom | BFO 2020 core PURL | Whole of BFO 2020 core minus 38 of its 40 object properties (`imports/bfo_remove_terms.txt`), as in 0.5.0. |
| ro | custom (explicit rule) | ro/releases/2026-09-04 | SLME BOT, plus a SPARQL update (`src/sparql/rheo-drop-ro-bfo-disjointness.ru`) that removes RO's disjointness axioms between a BFO class and an anonymous class (for example continuant disjoint with 'part of' some occurrent). 0.5.0 took the axioms of BFO classes from BFO 2020 only; with these RO axioms HermiT found STATO_0000143 Bayesian model selection and STATO_0000266 Bayes factor unsatisfiable (STATO says the process has part some Bayes factor). |
| iao, obi, omrse, cob, trans | slme BOT, base-filtered mirror | iao/2026-03-30, obi/2026-07-27, omrse/releases/2026-09-03, cob.owl (= 2025-12-15), trans/releases/2026-03-13 | `obi_terms.txt` gained OBI_0000750 and OBI_0000751, which the STATO module uses, so that OBI labels them (otherwise two ROBOT `missing_label` errors). |
| stato | custom | stato/releases/2026-04-20 | SLME BOT, obsolete OBI terms renamed to OBI's replacements (`imports/obi_obsolete_replacements.tsv`), STATO's has member, has numerator, has denominator removed, as in 0.5.0. |
| ogms | custom | ogms/2021-08-19 | SLME BOT with the same rename (OBI_0000011 planned process to COB_0000035). |
| vo | custom | vo/releases/2026-11-02 | ODK's `minimal` rule with `--individuals exclude` and the valid selector `individuals` (see 7.1). `vo_terms.txt` gained OBI_0600007, the upper term of the 0.5.0 MIREOT extract. |
| ncbitaxon | minimal, label only | taxslim GitHub release v2026-11-09 | Homo sapiens with its label, as in 0.5.0. |

### 2.4 Components, mapping sets, lean core, datatype definitions

- Components `rheo-rni.owl` and `rheo-uncertainty.owl`, maintained by hand. The edit file imports them (the seed did not add these imports; `update_repo` keeps them).
- SSSOM sets `rheo-heo` (198 rows at the set-up, 254 after the audit round 2 fix, 301 after the link review of 23 and 24 November 2026) and `rheo-obo` (52 rows at the set-up, 78 after the fix), `maintenance: manual`, released to `mappings/`. Their headers were not valid YAML (free text with ": " in `mapping_set_description`), so `sssom validate` failed; the values are now single-quoted (`setup/phase2_fix_sssom_yaml.py`), the text unchanged. Both passed `tsvalid` and `sssom validate` at the set-up; the sets as changed on 10 December 2026 have not been run through `sssom validate` yet. The same header problem is in the draft and submission copies.
- Lean core: the custom artefact `rheo-core.owl` (rule in `rheo.Makefile`) is a ROBOT BOT module of the edit file and the import modules, without the components, seeded with `src/ontology/rheo-core-terms.txt` (the 99 terms of core.tsv in PURL form), as `rheo-core.owl` was made for 0.5.0. Not reasoned, like the 0.5.0 file. Ontology IRI `http://purl.obolibrary.org/obo/rheo/rheo-core.owl`.
- Datatype definitions: ROBOT's `remove --axioms external` drops DatatypeDefinition axioms, which is why the 0.5.0 base file had none. `rheo.Makefile` extracts the five from the edit file (`tmp/rheo-datatype-definitions.ofn`) and merges them into the base file; the base recipe is otherwise ODK's own. The lean core uses none of the five datatypes and core.tsv does not list them, so it stays without them.

## 3. Imports

### 3.1 Sources and checksums (`src/ontology/tmp/phase2-sources.tsv`)

All 11 sources that 0.5.0 used match the SHA-256 in `imports/SOURCES.tsv`: BFO 2020 core, RO 2026-09-04, IAO 2026-03-30, OBI 2026-07-27, STATO 2026-04-20, OMRSE 2026-09-03, OGMS 2021-08-19, COB (cob.owl, still release 2025-12-15), TRANS 2026-03-13, VO 2026-11-02, NCBITaxon taxslim 2026-11-09. No version difference. OMO is new: release 2026-09-25, SHA-256 ab2c2791f189d44f9cc38a484ca3f449c7551f7eb53ff50376d2b81cb512b963. None of the sources has `owl:imports`, so nothing else was fetched. Total 95 MB.

### 3.2 Modules against 0.5.0 (`tmp/phase2-import-diff.json`, `tmp/phase2-seed-check.json`)

- Every one of the 88 external terms the edit file and components use is declared and labelled in the new modules, and every term in the term lists is there (apart from the terms the BFO and STATO rules remove on purpose).
- Every named logical axiom of every new module is also in the 0.5.0 module, except the two new OBI axioms of OBI_0000750 and OBI_0000751. BFO, IAO, OGMS, TRANS and VO keep all their 0.5.0 axioms; NCBITaxon is the same.
- The new modules are smaller where 0.5.0 carried extra context: RO 23 labelled entities instead of 122, STATO 57 instead of 93, OBI 37 instead of 58, OMRSE 23 instead of 32, COB 6 instead of 11. The difference is terms that BOT reached in 0.5.0 through axioms about other ontologies' terms (GO, CHEBI, UBERON, PR and CL stubs, and RO relations such as 'function of' that RHEO does not use). ODK's base-filtered mirrors drop those axioms before extraction. No term RHEO uses is lost.
- Annotations of imported terms are fewer, because ODK strips annotation properties RHEO does not use (for example IAO_0000111, IAO_0000232, STATO_0000032, creation dates).
- OMO now supplies OMO_0001000 and OMO_0003000, which IAO and the edit file supplied before. The edit file's own label, definer and parent of OMO_0003000 were removed, because with OMO imported they gave the term two labels (a ROBOT `multiple_labels` error).

## 4. Tests and release

- `make test_fast`: ELK reasoning on the edit file passes, the five SPARQL checks pass, the ROBOT report on the edit file and components finds no violations at any level, and the main release is in the OWL 2 DL profile.
- `make validate_mappings`: both SSSOM files pass.
- `make prepare_release_fast`: done. Version IRIs are `http://purl.obolibrary.org/obo/rheo/releases/2026-11-21/<file>`, `owl:versionInfo` is 0.5.1.

| Product | RHEO terms (live, obsolete) | Datatype definitions | DL profile | ELK | HermiT | ROBOT report (whole file) |
|---|---|---|---|---|---|---|
| rheo.owl (= rheo-full.owl) | 322 (314, 8) | 5 | in profile | consistent | consistent, 0 unsatisfiable | 0 errors |
| rheo-base.owl | 322 (314, 8) | 5 (0.5.0: none) | in profile | consistent | consistent | 0 errors, 1 warning |
| rheo-core.owl | 99 (99, 0) | none (none used) | in profile | consistent | consistent | 0 errors |
| rheo-simple.owl | 322 (314, 8) | none (ODK simple keeps only simple axioms) | in profile | consistent | consistent | 0 errors |

All warnings and infos of the full report are about imported terms (missing definitions in the sources, lowercase definitions and similar); none is about a RHEO term. The 0.5.0 full report had 134 warnings, the new one has fewer because the modules are smaller. The infos in `rheo-simple.owl` are `missing_superclass` for RHEO terms whose parent is an imported term, which ODK simple leaves out by design.

### 4.1 Release against the 0.5.0 OBO submission copy (`tmp/phase2-checks/diff-*.txt`)

- `rheo.owl` against the submission's `rheo-full.owl`: no axiom that mentions a RHEO term differs. All other differences are in the imported parts (section 3.2) and the header.
- `rheo-base.owl` against the submission's `rheo-base.owl`: the header (version IRI, versionInfo, prior version, citation, ODK's `dc:type` base-file marker) and the five datatype definitions. Nothing else.
- `rheo-core.owl` against the submission's `rheo.owl` (the lean core): no axiom that mentions a RHEO term differs; the rest is the smaller import content and the header. The parent of RHEO_0000111 is BFO process in the lean core and entity change process in full and base, as in 0.5.0.

## 5. Every difference from 0.5.0, in one list

1. Term IRIs are OBO PURLs (as in the submission copy). Module membership is shown by the file, and `rdfs:isDefinedBy` is `http://purl.obolibrary.org/obo/rheo.owl` for every term.
2. Version IRIs follow the OBO date pattern; `owl:versionInfo` is 0.5.1; prior version is the 0.5.0 release; citation says 0.5.1.
3. The base file carries the five datatype definitions.
4. OMO is imported; the edit file's own copy of OMO_0003000's label, definer and parent is gone.
5. The components do not import the core; the core imports them (ODK layout).
6. Import modules are ODK-built and smaller (section 3.2); OBI also supplies OBI_0000750 and OBI_0000751; RO's disjointness axioms on BFO classes are left out (as in effect in 0.5.0).
7. SSSOM headers are quoted for valid YAML; the rows are unchanged.
8. The header comments "This file is the editable core..." and "The terms RHEO reuses from..." are gone (phase 1), as in the submission copy.
9. `rheo.obo` and the JSON files are new formats; the OBO file drops what OBO format cannot hold (datatype properties, datatype definitions, most OWL axioms).

## 6. The 258-check demonstration

`tests-odk/` is a copy of the draft's `tests/` (harness, example data, SHACL shapes, competency questions, expected answers unchanged). The ODK edit file and components were converted to Turtle and mapped back to the healtheconomics.wiki IRIs that the data and shapes use, the ODK import modules (OMO included) were converted to RDF/XML and put in `tests-odk/imports/`, and `run_demo.py` was run unchanged. Result: 256 of 258 pass (`src/ontology/tmp/phase2-tests-run.txt`, `tests-odk/demo-report.md`). The two failures:

- "Each module imports the core release it was built with": in ODK the edit file imports the components and the components import nothing. A layout difference by design.
- "No literal uses xsd:date": three OMO annotation properties carry `xsd:date` creation dates in OMO itself. Annotation values are allowed any datatype in OWL 2 DL; the 0.5.0 check predates the OMO import. Either the check exempts imported annotation properties or the OMO module is filtered.

A first run found three more failures, all fixed: TRANS_0000000 had lost its definition (section 2.3), and two module-membership checks failed only because the test copy's IRI mapping marked four core terms that the components also annotate as module terms (fixed in `setup/phase2_prepare_tests.py`).

## 7. ODK 1.6.1 points found on the way

1. The `minimal` module rule has no `--individuals` option on its extract and uses the selector "individual" instead of "individuals" (ROBOT says "individual is not a valid selector and will be ignored"), so named individuals are kept. VO uses a corrected copy of the rule. NCBITaxon is unaffected (no individuals).
2. `make update_repo` needs the ROBOT plugins in `tmp/plugins` (`make all_robot_plugins` first), otherwise `odk:import` is an unknown command.
3. SSSOM mapping sets need `use_mappings: true` as well as `sssom_mappingset_group`.
4. The seed does not add component imports to the edit file.
5. ROBOT `remove --trim false` removes an axiom only when every object in it is selected, anonymous parts included, so it cannot remove `DisjointClasses(BFO class, expression)`; a SPARQL update does it.

## 8. What was left after phase 2 (historical, most items are done)

1. SHACL shape files are not in the ODK repository yet. Proposal: keep them in `src/shapes/` with PURL IRIs, release them as extra assets and run pySHACL as a custom test target (the demonstration already shows the shapes work with the ODK ontology files).
2. The 0.5.0 Python passes are no longer the build. Planned 0.5.1 changes must be made in the edit file (Protege or scripts against the OFN file).
3. The two remaining demonstration failures need a decision (section 6). If the harness is to become part of ODK QC, it should read the PURL IRIs directly instead of the mapped-back copy.
4. Curator text that still names 0.5.0 files: the edit file description mentions `rheo-rni.ttl` and `rheo-uncertainty.ttl`; the tracker is still the healtheconomics-ontologies one; `src/metadata/rheo.md` still has a Travis job and blank contact.
5. The SSSOM header quoting and the base datatype definitions should also go into the public 0.5.x release.
6. `make refresh-imports` (the normal, downloading target) was not run as such; its two halves were (download plus mirror recipes, then `no-mirror-refresh-imports`). The first run on a new machine downloads about 95 MB.
7. Nothing is in git. When the organisation is decided: `git init` on a branch, review, push, then the PURL configuration (`src/metadata/rheo.yml`) and registry entry (`src/metadata/rheo.md`) for the OBO request.

## 9. How phase 2 was rerun (historical; the audit and fix runs used the audit1, curator22 and builderb scripts in setup/)

From PowerShell (PATH line first), with this folder mounted at /work and the submission copy at /sub (read only):

```
docker run --rm --network none -e ROBOT_JAVA_ARGS=-Xmx6G -v "<this folder>:/work" -v "<the 0.5.0 submission copy>:/sub:ro" -w /work/src/ontology obolibrary/odkfull:v1.6.1 bash -c "tr -d '\r' < /work/setup/phase2_all.sh > /tmp/all.sh && bash /tmp/all.sh"
```

then `python -I setup/phase2_prepare_tests.py` and `python -I run_demo.py` in `tests-odk/`. About 15 minutes for the build and checks, and 25 minutes for the demonstration.


## Decisions of 21 November 2026

- Main OBO product is `rheo.owl`, the ODK full release (all live terms with the imported terms they use). The lean core `rheo-core.owl` ships alongside and is now listed in `src/metadata/rheo.md`.
- The OBO contact is Darrin Baines, with his email address set in `src/metadata/rheo.md` only. His GitHub username is darrinbaines (set as contact github).
- The base products in `src/metadata/rheo.md` are now named as base releases rather than main releases.

## Content changes after the set-up

- 21 November 2026: nine new classes from the RHEO gap list (RHEO_0000161 to RHEO_0000169), two widened definitions (RHEO_0000073, RHEO_0000150) and twelve new rows in `rheo-heo.sssom.tsv`, made in `src/ontology/rheo-edit.owl` and `src/mappings/rheo-heo.sssom.tsv` and rebuilt with `STEPS="phase2_test phase2_release phase2_diff"`. Details in `CHANGELOG.md`; the files as they were before are kept with the curators' backups, outside this repository.
- 21 November 2026 (later): both reviews of the nine classes applied (an ontology review and a health economics review), definition sources replaced by sources that were read, `src/ontology/multiple-parents.tsv` created, one more SSSOM row (211 rows), rebuilt the same way. Files before this step are kept with the curators' backups.

## Audit round 2 fix, modelling and identifiers (22 November 2026)

Applied by the round 2 builder for modelling and identifiers; the item-by-item record is kept with the curators' audit records. The release date and version IRIs stay 2026-11-21.

- **Imports (A5).** Import modules stay SLME BOT extracts. OBO does not require minimal imports, and BOT keeps the named ancestors that term browsers and the reasoner need. ODK minimal, filter or STAR modules were considered for OBI, STATO and IAO and not adopted in 0.5.1, because each would need the DL profile, both reasoners and the demonstration rerun for a smaller file only. VO was dropped in the round 2 fix. The 39 missing_definition warnings on BFO 2020 classes are accepted, because BFO 2020 core gives its definitions as skos:definition, not IAO_0000115. Four unused seeds were dropped (OBI_0600007, OGMS_0000031, OMRSE_00000012, STATO_0000673).
- **New seeds.** OGMS_0000100 inpatient encounter (D1), OBI_0600015 group assignment (F7) and RO_0002234 has output (F11). The OGMS, OBI, RO, OMRSE and STATO modules were rebuilt from the existing mirrors with `make IMP=true MIR=false` (script `setup/builderb_build.sh`), so they now carry the 2026-11-21 version IRI. The other modules were not rebuilt and still carry 2026-11-22 (audit item A6).
- **PDRO (F6).** New import for drug dispensing process (PDRO_0000100), which replaces the obsolete medicine dispensing. The PDRO file was not downloaded in the fix run, so `imports/pdro_import.owl` was written by hand from the EBI OLS4 record (label, definition, parent planned process renamed to COB_0000035, as for OGMS) and `imports/SOURCES.tsv` has no checksum for it yet. The custom rule `$(IMPORTDIR)/pdro_import.owl` in rheo.Makefile rebuilds it from the pinned file once the mirror is refreshed. (Done on 27 December 2026, see the last section.)
- **Custom import rules (A1).** The custom rules in rheo.Makefile (bfo, stato, ogms, ro, pdro) are inside `ifeq ($(IMP),true)`, so `make test IMP=false PAT=false MIR=false` no longer needs the mirrors.
- **RNI product (F15).** `components/rheo-rni.owl` became `src/ontology/rheo-rni-edit.owl`, which imports the 2026-11-21 rheo.owl and is built by the rheo-rni.owl rule into the custom release artefact `rheo-rni` (OWL, OBO and JSON). It is no longer an ODK component, so `rheo.owl` does not contain the five RNI classes. `catalog-v001.xml` maps the 2026-11-21 rheo.owl version IRI to the rheo.owl built in src/ontology. The Makefile was regenerated with `make update_repo`. The copy of rheo-odk.yaml at the repository root was deleted; src/ontology/rheo-odk.yaml is the only one, and the setup scripts no longer copy it.
- **Data profile (F5).** All 76 data properties and the 5 datatypes are obsolete, with oboInOwl:consider naming the profile term, and the datatype definition customisation of the base rule was removed. The record fields are in `profile/` (SHACL shapes, crosswalk, README).
- **Base product (A4).** The base rule merges `rheo-external-labels.ofn`, the labels of IAO_0000109 measurement datum and OMRSE_00000929 household income, which RHEO disjointness axioms name, so that OBO format writes no unlabelled stub terms.
- **Lean core (A3).** The core rule merges `rheo-annotation-property-labels.ofn` (declarations and labels of the IAO annotation properties the core uses) and converts with the dcterms prefix the other products use. The core list `rheo-core-terms.txt` now has 149 terms, because a BOT module of the old 99 terms pulls in the 50 classes and relations that the new existential axioms and the grouped disjointness axioms name (A9); with the list extended, the core is again closed.
- **UBERON labels (A7).** `imports/uberon_labels.ofn` labels UBERON_0000465 and UBERON_0000477, which still reach the release through COB and OBI axioms after the import rebuild. It is merged into rheo-full.owl (and so rheo.owl) and rheo-core.owl. oboInOwl SynonymTypeProperty is left without a label, as a known warning.
- **Quick checks only.** On copies, the edit file merged with its component and imports, and the RNI product merged with that copy, are in the OWL 2 DL profile and ELK finds them consistent with no unsatisfiable class (`setup/builderb_check.sh`). The full release, HermiT and the 258-check demonstration were not run in this step.

## Audit round 2 fix, mappings and documentation (22 November 2026)

- **Mappings.** Both sets were changed for items D1 to D21 and copied to `mappings/` (see `CHANGELOG.md`). The HEO set now has per-row subject_source_version, object_source and object_source_version columns, because two of its objects (stage-migration and will-rogers-phenomenon) are not in HEO 2.0.1 and five of its subjects come from RO, BFO, OGMS and PDRO. sssom-py 0.4.18 is known to fail on OWL conversion of sets with mixed sources (audit item D19); validation and JSON and RDF conversion pass.
- **No build in this step.** Docker, ROBOT and the reasoners were not run. The header edits and two editor note edits in the edit files were made as exact text replacements in the functional syntax, so the next release run normalises them.
- **Public repository (E17).** `.gitignore` leaves out `backup-*/`, Python caches, `setup/`, `obo-request/` and the working notes of 21 November 2026. This file is kept public as the record of the ODK set-up, with the local paths taken out.

## Fixes after the first outside review (27 December 2026)

- **PDRO source (issue 1).** The dated PDRO address did not resolve, so `make refresh-imports` stopped there and never reached TRANS and NCBITaxon. PDRO is now read from the commit behind its release tag v2026-06-09, and `imports/SOURCES.tsv` has its checksum and size. The module rule drops labels and definitions in languages other than English (`src/sparql/rheo-english-labels-only.ru`), because the file has French ones as well and OBO allows one label and one definition per term. `make refresh-imports` was run on a clone with no mirrors and went through all twelve modules; `pdro_import.owl` changed and the other eleven came out identical to the committed files.
- **Checks of the built and the released files (issue 2).** `make test` reads the edit file, with ELK, and its ROBOT report counts RHEO terms only. Two targets in `rheo.Makefile` add HermiT and the ROBOT report with imported terms included, on `rheo.owl` and `rheo-rni.owl`. `make built_checks` builds the two files from the edit files and import modules and checks those, so a mistake in a source is found even if the release files were not rebuilt. It deletes older built copies first. `make release_checks` checks the committed files at the repository root, and the mapping sets. `.github/workflows/release-checks.yml` runs both on every push and pull request to main, and runs the demonstration as a second job. It is a file of its own because `make update_repo` rewrites `qc.yml`.
- **Why imported terms count in the report.** On the released files the report has 0 errors with imported terms and 0 without. They count because the import modules are merged into `rheo.owl`, so a user receives their errors as RHEO's. A second label in French on an imported PDRO term, planted as a test, gave 2 errors with imported terms and none without.
- **Mapping check.** `sssom validate` leaves out a row it cannot read and still ends with success. `make mappings_release` fails in that case, and when a released copy differs from the file in `src/mappings/`. Some bad rows still pass both. In tests on 27 December 2026 these were a predicate without its prefix (`closeMatch`), a subject ID that was only a number, and a row given twice, so new mapping rows need to be read by a person as well.
- **Demonstration.** It tests the committed release, not a fresh build. A change in an edit file or an import module reaches it only after `make prepare_release`, and until then only `make test` and `make built_checks` cover the change. It takes about half an hour, so it is not run twice. `tests-odk/run_demo.py` reads `rheo.owl`, `rheo-rni.owl`, `profile/` and `mappings/`, and the example records and queries use OBO PURLs. The copies with the former addresses that it used before (section 6) are removed.
- **Rerunning `make update_repo`.** Run `make all_robot_plugins` first (section 7, point 2). Then undo two side effects with git: the push trigger it adds to `.github/workflows/docs.yml`, and the new order of some annotation lines in `rheo-edit.owl`, which changes no content.
- **Release date.** It stands in four files in `src/ontology`: `rheo.Makefile` (VERSION), `rheo-rni-edit.owl` (the import), `catalog-v001.xml` and `catalog-release.xml`. `built_checks` and `release_checks` stop when they differ, because ROBOT would then look for `rheo.owl` on the web.

## Simpler release set-up (30 December 2026, issue 3)

This replaces what earlier sections say about the release date, the lean core, the RNI product, the base and full rules and the UBERON labels.

- **Products.** `release_artefacts` in `rheo-odk.yaml` has `base` only, and `primary_release` stays `full`. ODK makes `rheo.owl` from `rheo-full.owl`, which stays in `src/ontology` and is not committed.
- **RNI typology.** `src/ontology/rheo-rni-edit.owl` is the component `components/rheo-rni.owl` again, as in phase 1, and the edit file imports it. No file imports `rheo.owl` any more, so no dated address is needed in the catalogue, and `catalog-release.xml` is gone.
- **UBERON.** `imports/uberon_import.owl` is an ODK minimal module from the common-anatomy subset of UBERON 2026-11-05. It had two classes, and since 31 December 2026 it also has life-death temporal boundary (UBERON_0035944) and its parent (UBERON_0035943). The full UBERON file is large and was not needed.
- **Release date.** `rheo.Makefile` no longer sets VERSION. For a given date, run `sh run.sh make VERSION=2026-11-21 prepare_release`.
- **Generated files.** Docker was not available, so `make update_repo` was not run. The matching parts of `src/ontology/Makefile` and `catalog-v001.xml` were changed by hand to what the ODK 1.6.1 templates give, `.github/workflows/docs.yml` was deleted, and the UBERON module was built with ROBOT 1.9.11 from the steps of the ODK recipe without the two `odk:normalize` steps. The next `make update_repo` and `make refresh-imports` should confirm them.
- **Checks.** The release files were built with ROBOT 1.9.11 from the ODK recipes. The SPARQL checks and the ROBOT report on the edit file passed, `rheo.owl` and `rheo-base.owl` are in the OWL 2 DL profile and have no errors in the ROBOT report, HermiT finds `rheo.owl` consistent with no unsatisfiable class, and the demonstration passed 260 of 260 checks. `sssom validate` and the ODK build itself run on GitHub.
