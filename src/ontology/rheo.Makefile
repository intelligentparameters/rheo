## Customize Makefile settings for rheo
##
## If you need to customize your Makefile, make
## changes here rather than in the main Makefile

## ----------------------------------------------------------------------------------------------------------------
## Versions (decision of 20 November 2026). Version IRIs follow the OBO date pattern
## http://purl.obolibrary.org/obo/rheo/releases/YYYY-MM-DD/<file>; owl:versionInfo carries the RHEO version number.
## ----------------------------------------------------------------------------------------------------------------
## The date is today's, as ODK sets it (TODAY, VERSION). For another date give it on the command line, for example
## `sh run.sh make VERSION=2026-11-21 prepare_release` (issue 3). What is still changed by hand for each
## release, like the number below, is listed in CONTRIBUTING.md.
RHEO_VERSION_INFO = 0.5.1
ANNOTATE_ONTOLOGY_VERSION = annotate -V $(ONTBASE)/releases/$(VERSION)/$@ --annotation owl:versionInfo $(RHEO_VERSION_INFO)

## ----------------------------------------------------------------------------------------------------------------
## RHEO custom import modules (phase 1 of the ODK setup, 20 November 2026; see ODK-SETUP-NOTES.md).
## They reproduce three steps of the 0.5.0 Python build (src/build_0_5_0.py, build_imports) that ODK's standard
## module types do not cover. Each overrides the "custom module" placeholder rule of the generated Makefile.
## ----------------------------------------------------------------------------------------------------------------

ifeq ($(IMP),true)
## The custom import rules below need the mirrors, which git does not keep, so they run only when IMP=true, like ODK's
## own import rules (audit round 2, A1). Without the guard, "make test IMP=false" failed on a fresh clone.

## BFO 2020 core with every class. Of its 40 object properties only BFO_0000055 (realizes) and BFO_0000066 (occurs in),
## whose IRIs RO shares, are kept; the 38 in imports/bfo_remove_terms.txt are removed with every axiom that uses them,
## because RHEO uses the RO relations (Review A M3, 0.5.0). No extraction: the module is the whole of BFO 2020 core.
$(IMPORTDIR)/bfo_import.owl: $(MIRRORDIR)/bfo.owl $(IMPORTDIR)/bfo_remove_terms.txt | all_robot_plugins
	$(ROBOT) annotate --input $< --remove-annotations \
		 odk:normalize --add-source true \
		 remove --term-file $(IMPORTDIR)/bfo_remove_terms.txt --axioms all --trim true \
		 odk:normalize --base-iri $(URIBASE) --subset-decls true --synonym-decls true \
		 repair --merge-axiom-annotations true \
		 $(ANNOTATE_CONVERT_FILE)

## STATO: SLME BOT from the base-filtered mirror, after the obsolete OBI terms it still uses are renamed to OBI's own
## replacements (imports/obi_obsolete_replacements.tsv). STATO's has member, has numerator and has denominator
## (imports/stato_remove_terms.txt) are then removed with every axiom that names them (--trim true), because RHEO uses
## the RO relations (Review A M3, 0.5.0). Audit round 1 (L1): with --trim false, as before, ROBOT kept every axiom that
## also names an entity outside the list, so has numerator and has denominator stayed in the release with labels that
## duplicate RO_0020202 and RO_0020203 (OBO Dashboard FP07 error). --trim true also drops STATO's equivalence axiom for
## ratio (STATO_0000184), which used them. Renaming them to the RO relations was tried and rejected, because RO gives
## those relations a PATO quality domain and range, which would make STATO's ratio (a data item) a quality.
$(IMPORTDIR)/stato_import.owl: $(MIRRORDIR)/stato.owl $(IMPORTDIR)/stato_terms.txt $(IMPORTDIR)/stato_remove_terms.txt \
			       $(IMPORTDIR)/obi_obsolete_replacements.tsv $(IMPORTSEED) | all_robot_plugins
	$(ROBOT) annotate --input $< --remove-annotations \
		 odk:normalize --add-source true \
		 rename --mappings $(IMPORTDIR)/obi_obsolete_replacements.tsv --allow-missing-entities true --allow-duplicates true \
		 extract --term-file $(IMPORTDIR)/stato_terms.txt $(T_IMPORTSEED) \
		         --copy-ontology-annotations true --force true \
		         --individuals exclude --method BOT \
		 remove --term-file $(IMPORTDIR)/stato_remove_terms.txt --axioms all --trim true \
		 remove $(foreach p, $(ANNOTATION_PROPERTIES), --term $(p)) \
		        --term-file $(IMPORTDIR)/stato_terms.txt $(T_IMPORTSEED) \
		        --select complement --select annotation-properties \
		 odk:normalize --base-iri $(URIBASE) --subset-decls true --synonym-decls true \
		 repair --merge-axiom-annotations true \
		 $(ANNOTATE_CONVERT_FILE)

## OGMS 2021-08-19: SLME BOT from the base-filtered mirror, after the obsolete OBI terms it still uses (OBI_0000011
## planned process) are renamed to OBI's own replacements, so the release has no obsolete parent.
$(IMPORTDIR)/ogms_import.owl: $(MIRRORDIR)/ogms.owl $(IMPORTDIR)/ogms_terms.txt \
			      $(IMPORTDIR)/obi_obsolete_replacements.tsv $(IMPORTSEED) | all_robot_plugins
	$(ROBOT) annotate --input $< --remove-annotations \
		 odk:normalize --add-source true \
		 rename --mappings $(IMPORTDIR)/obi_obsolete_replacements.tsv --allow-missing-entities true --allow-duplicates true \
		 extract --term-file $(IMPORTDIR)/ogms_terms.txt $(T_IMPORTSEED) \
		         --copy-ontology-annotations true --force true \
		         --individuals exclude --method BOT \
		 remove $(foreach p, $(ANNOTATION_PROPERTIES), --term $(p)) \
		        --term-file $(IMPORTDIR)/ogms_terms.txt $(T_IMPORTSEED) \
		        --select complement --select annotation-properties \
		 odk:normalize --base-iri $(URIBASE) --subset-decls true --synonym-decls true \
		 repair --merge-axiom-annotations true \
		 $(ANNOTATE_CONVERT_FILE)

## RO: ODK's SLME BOT rule (explicit rule, so it takes precedence over the generated pattern rule), plus one step. RO
## asserts general axioms about BFO classes (for example continuant disjoint with 'part of' some occurrent). The RO
## mirror keeps them because they mention part of (BFO_0000050, an RO-owned IRI). 0.5.0 took BFO class axioms from
## BFO 2020 only, and with these RO axioms HermiT finds STATO_0000143 and STATO_0000266 unsatisfiable (STATO says a
## Bayesian model selection has part some Bayes factor). The step removes the disjointness axioms between a BFO class and an anonymous class expression from the RO module, with the SPARQL
## update ../sparql/rheo-drop-ro-bfo-disjointness.ru (ROBOT remove cannot select an axiom with an anonymous part).
$(IMPORTDIR)/ro_import.owl: $(MIRRORDIR)/ro.owl $(IMPORTDIR)/ro_terms.txt $(SPARQLDIR)/rheo-drop-ro-bfo-disjointness.ru | all_robot_plugins
	$(ROBOT) annotate --input $< --remove-annotations \
		 odk:normalize --add-source true \
		 extract --term-file $(IMPORTDIR)/ro_terms.txt --force true --copy-ontology-annotations true \
		         --individuals exclude --method BOT \
		 query --update $(SPARQLDIR)/rheo-drop-ro-bfo-disjointness.ru \
		 remove $(foreach p, $(ANNOTATION_PROPERTIES), --term $(p)) --term-file $(IMPORTDIR)/ro_terms.txt \
		        --select complement --select annotation-properties \
		 odk:normalize --base-iri $(URIBASE) --subset-decls true --synonym-decls true \
		 repair --merge-axiom-annotations true \
		 $(ANNOTATE_CONVERT_FILE)

## PDRO 2026-06-09 (audit round 2, F6): as the OGMS rule. PDRO places drug dispensing process under the obsolete OBI
## planned process (OBI_0000011), which the rename turns into COB_0000035. PDRO has labels and definitions in English and
## French; ../sparql/rheo-english-labels-only.ru drops those in other languages and keeps the ones without a language tag.
$(IMPORTDIR)/pdro_import.owl: $(MIRRORDIR)/pdro.owl $(IMPORTDIR)/pdro_terms.txt \
			      $(IMPORTDIR)/obi_obsolete_replacements.tsv $(IMPORTSEED) \
			      $(SPARQLDIR)/rheo-english-labels-only.ru | all_robot_plugins
	$(ROBOT) annotate --input $< --remove-annotations \
		 odk:normalize --add-source true \
		 rename --mappings $(IMPORTDIR)/obi_obsolete_replacements.tsv --allow-missing-entities true --allow-duplicates true \
		 extract --term-file $(IMPORTDIR)/pdro_terms.txt $(T_IMPORTSEED) \
		         --copy-ontology-annotations true --force true \
		         --individuals exclude --method BOT \
		 query --update $(SPARQLDIR)/rheo-english-labels-only.ru \
		 remove $(foreach p, $(ANNOTATION_PROPERTIES), --term $(p)) \
		        --term-file $(IMPORTDIR)/pdro_terms.txt $(T_IMPORTSEED) \
		        --select complement --select annotation-properties \
		 odk:normalize --base-iri $(URIBASE) --subset-decls true --synonym-decls true \
		 repair --merge-axiom-annotations true \
		 $(ANNOTATE_CONVERT_FILE)

endif # IMP=true

## ----------------------------------------------------------------------------------------------------------------
## Checks of the built and of the released ontology (issue 2), run by .github/workflows/release-checks.yml.
## `make test` checks the edit file, with ELK, and its ROBOT report only counts RHEO's own terms. These targets check
## rheo.owl with HermiT, and with the ROBOT report without --base-iri, so an error on an imported term fails as well. The
## import modules are pinned and merged into rheo.owl, so users receive those errors as ours.
## - built_checks      builds rheo.owl from the sources here and checks it (reason_built, report_built). A mistake in
##                     an edit file or an import module fails here even when the release files were not rebuilt. With
##                     `make -k` the report also runs when HermiT fails.
## - release_checks    checks the committed file at the repository root, which users download (reason_release,
##                     report_release), and the mapping sets (mappings_release).
## - mappings_release  validate_mappings, and the released copies in mappings/ are the ones that were validated. sssom
##                     leaves out a row it cannot read and still ends with success, so that message fails here too.
## ----------------------------------------------------------------------------------------------------------------

## Arguments of the two recipes: folder of rheo.owl, name for the output files.
define hermit
	$(ROBOT) reason --input $(1)/rheo.owl --reasoner HermiT \
		--equivalent-classes-allowed asserted-only --output $(TMPDIR)/rheo-$(2)-hermit.owl
endef

define full_report
	$(ROBOT) report --input $(1)/rheo.owl $(REPORT_LABEL) $(REPORT_PROFILE_OPTS) \
		--fail-on $(REPORT_FAIL_ON) --print 20 --output $(REPORTDIR)/rheo-$(2)-report.tsv
endef

.PHONY: built_checks
built_checks: reason_built report_built

## The old files are deleted first, so that a failed build leaves nothing to check and an older copy is never read.
.PHONY: build_for_checks
build_for_checks:
	rm -f $(EDIT_PREPROCESSED) $(ONT)-full.owl $(ONT).owl
	$(MAKE) $(ONT).owl

.PHONY: reason_built
reason_built: build_for_checks | $(TMPDIR)
	$(call hermit,.,built)

.PHONY: report_built
report_built: build_for_checks | $(REPORTDIR)
	$(call full_report,.,built)

.PHONY: release_checks
release_checks: reason_release report_release mappings_release

.PHONY: reason_release
reason_release: | $(TMPDIR)
	$(call hermit,$(RELEASEDIR),release)

.PHONY: report_release
report_release: | $(REPORTDIR)
	$(call full_report,$(RELEASEDIR),release)

.PHONY: mappings_release
mappings_release: | $(TMPDIR)
	@$(MAKE) validate_mappings > $(TMPDIR)/mappings-release.log 2>&1; rc=$$?; cat $(TMPDIR)/mappings-release.log; exit $$rc
	@if grep -E "not well-formed|: E[0-9]+: |No attr for" $(TMPDIR)/mappings-release.log > /dev/null; then \
		echo "ERROR: a mapping row or column could not be read, see above"; exit 1; fi
	$(foreach n,$(MAPPINGS),cmp $(MAPPINGDIR)/$(n).sssom.tsv $(RELEASEDIR)/mappings/$(n).sssom.tsv &&) true
