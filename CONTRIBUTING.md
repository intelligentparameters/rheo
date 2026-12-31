# Contributing to the Real Health Economics Ontology

Thank you for helping with the Real Health Economics Ontology (RHEO). This file says how to ask for a change, the rules every RHEO term follows, and how changes are made.

## Asking for a new term or a change

Open an issue at https://github.com/intelligentparameters/rheo/issues, using one of the two issue templates (new term request, or problem with an existing term). One issue per term or per problem works best.

Before asking for a new term, check whether it already exists, as a label or an alternative label, in RHEO (`iri-map.tsv` lists every term) and in the OBO ontologies RHEO imports (BFO, RO, IAO, OBI, COB, STATO, OMRSE, OGMS, PDRO, TRANS, NCBITaxon and OMO). If the term belongs in one of those ontologies, RHEO will ask for it there rather than add its own. [docs/scope.md](docs/scope.md) says what RHEO covers and where it sits close to other ontologies.

For a new term, please give:

- the label you suggest, in UK English and in lower case unless it is a proper name;
- a definition in the form "A [parent term] that [what makes it different]";
- the parent term, from RHEO or from an OBO Foundry ontology, with its identifier;
- one example of the thing in practice;
- a published source for the definition that you have read, as a full reference with the section, chapter or page that supports it.

For a problem with an existing term, give the term's identifier (for example RHEO_0000172), say what is wrong and suggest a correction, with a source if there is one.

## Rules for RHEO terms

### Definition sources

- Every definition cites, with IAO_0000119 (definition source), a published source that someone has read. An editor note (IAO_0000116) records what was read and which passage supports the definition, and says when only part of a source (for example an abstract) was read.
- Where 0.5.1 stands. All 238 live terms cite a definition source and have an editor note recording what was read. 20 of them record that at least one cited source was read as an abstract only. 29 cite a term of another ontology as a source, read in that ontology's release or its OLS record. The 4 transition record classes of the RNI typology rest on Baines 2008, which was read on 31 December 2026 in a copy supplied by its author. 12 terms are in the curators' list of sources still to be read, and their notes say what is missing. No term cites the three textbooks (Drummond et al. 2015, Briggs et al. 2006, Brazier et al. 2017) that were cited without a reading record before 22 November 2026; open sources that were read replaced them.
- "HealthEconomics.wiki editorial" is not accepted as a definition source, and neither is a HealthEconomics.wiki page on its own. The wiki is where a definition starts (see "The wiki chain" below), not what it cites.
- A source is not cited for something it does not say. If no source that was read supports a definition, say so in the issue rather than cite the nearest plausible source. The curators then decide, term by term, whether to find a source, change the definition, or record the definition as RHEO's own in an editor note that names the reviewer.

### The wiki chain

RHEO classes are grounded in the concept pages of HealthEconomics.wiki, which are linked to the Health Economics Ontology (HEO). For each class the chain runs:

1. a HealthEconomics.wiki concept page for the idea, which cites a key text;
2. the page is listed in a topic glossary and on its topic page;
3. the RHEO definition cites a source that was read, normally the page's key text, and an editor note records what was read;
4. a row in `src/mappings/rheo-heo.sssom.tsv` links the class to the HEO concept, with the SKOS match type and a one-sentence reason.

The mapping set is where the chain is recorded for every class, since its rows name the concept page of each class. The nine classes added on 21 November 2026 (RHEO_0000161 to RHEO_0000169) also have an editor note beginning "Definition source chain" that records the page, its key text and what was read. For the other classes the curators check the remaining steps (key text, glossary, topic) in their chain check, which is kept with the release records and is not part of this repository. A new class should come with its mapping row and, where it can, a "Definition source chain" note.

### One asserted parent

Each class has one asserted parent. A second asserted parent is allowed only when it comes from an OBO ontology, and the class must then be listed, with its reason, in [`src/ontology/multiple-parents.tsv`](src/ontology/multiple-parents.tsv). A class never has three. The ODK build checks this rule: the SPARQL check src/sparql/rheo-multiple-parents-violation.sparql fails on any RHEO class with two asserted named parents that is not in its list, which must be kept in step with multiple-parents.tsv.

### Spelling and labels

- RHEO text (labels, alternative labels, definitions, examples and editor notes) uses UK English: "organisation", "authorisation", "annualisation", "randomised", "behaviour", "programme", "modelling".
- Imported terms keep their own labels, so when RHEO text names an imported class it uses that class's label as it is, for example OBI "organization" (OBI_0000245) or OMRSE "insurance organization" (OMRSE_00000093).
- Labels are in lower case unless they are proper names. Each term has one label, and no RHEO label repeats the label of another RHEO term or of an imported term.

### Reuse and identifiers

- Terms of other ontologies are used by their own IRIs and are not redefined. A new imported term must be added to its term list in `src/ontology/imports/` (for example `obi_terms.txt`), because the import modules are built from those lists only; declaring the term in Protege is not enough.
- New RHEO identifiers are allocated by the curators, following [docs/id-policy.md](docs/id-policy.md). Identifiers are never reused.
- From the first release with OBO PURLs, a term is withdrawn by making it obsolete, never by deleting it, as described in README.md under "Versioning and deprecation".

## How changes are made

RHEO is built with the Ontology Development Kit (ODK).

1. Clone the repository (or fork it, if you are not a curator) and create a branch, for example `git checkout -b issue-123`.
2. Edit `src/ontology/rheo-edit.owl`, or the uncertainty module or the RNI typology in `src/ontology/components/`, in Protege or with a script against the OWL functional syntax file. Do not edit the release files at the repository root.
3. From `src/ontology`, run `sh run.sh make test` and `sh run.sh make built_checks IMP=false PAT=false MIR=false`, and fix any failure. The second builds `rheo.owl` from your changes and checks it with HermiT and the full ROBOT report, imported terms included.
4. Commit, push and open a pull request that refers to the issue.

Both curators, Darrin Baines and Michelle Ashley, read every change before it is merged. Changes to the meaning of a term, such as a new definition, a new parent or a new label, are decided by the curators. Releases are made by the curators with `sh run.sh make prepare_release` and checked with `sh run.sh make release_checks`. A release gets the date of the day it is built, and `VERSION=YYYY-MM-DD` on the command line gives it another date. Some things are still changed by hand for each release: `dcterms:issued` in `rheo-edit.owl` and its components, the date and version in `CITATION.cff`, the version number in `rheo.Makefile` (`RHEO_VERSION_INFO`), and the dates and versions in the application profile and the mapping files. The standard ODK workflows are described in [docs/odk-workflows](docs/odk-workflows/index.md), and the OBO Academy guides on [term requests](https://oboacademy.github.io/obook/howto/term-request/) and [pull requests](https://oboacademy.github.io/obook/howto/github-create-pull-request/) are a good general introduction.

## How definitions were drafted

Definitions, editor notes and mapping reasons in RHEO were drafted with software assistance, by AI agents working under the curators' direction. The agents searched for sources, read the open ones and proposed wording, and the editor notes record what was read, which passage supports the definition and on what date. The curators check definitions against those recorded readings and decide every change of meaning. Where a source could not be read, for example because it is a book or behind a paywall, the note says so and the term is listed for a curator to read.

## Response time

The curators aim to reply to every new issue and pull request within 5 working days.

## Licence of contributions

RHEO is published under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). By contributing, you agree that your contribution is published under the same licence. Contributors are credited in the changelog.

## Behaviour

Please be kind and patient in the tracker. RHEO follows the OBO Foundry code of conduct; see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
