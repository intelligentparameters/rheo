# How to contribute to RHEO

Questions, problems and requests for new or changed terms go to the issue tracker, https://github.com/intelligentparameters/rheo/issues. Please use one of the two issue templates (new term request, or problem with an existing term).

The full rules are in [CONTRIBUTING.md](https://github.com/intelligentparameters/rheo/blob/main/CONTRIBUTING.md). In short:

- **Sources.** Every definition cites a published source that someone has read, and an editor note records the passage, or says what could not be read. "HealthEconomics.wiki editorial", or a wiki page on its own, is not accepted as a definition source.
- **The wiki chain.** Each class is traced from a HealthEconomics.wiki concept page and its key text to the RHEO definition. The mapping row to the HEO concept records the page for every class.
- **One asserted parent.** A second parent is allowed only from an OBO ontology and only when the class is listed in `src/ontology/multiple-parents.tsv`. No class has three.
- **UK spelling.** RHEO text uses UK English ("organisation", "randomised"). Imported labels keep their own spelling, such as OBI "organization" when naming that class.
- **Reuse first.** If a term belongs in an OBO ontology that RHEO imports, RHEO asks for it there. [Scope, modelling principles and overlap](scope.md) lists the known overlaps.
- **Identifiers.** The curators allocate new identifiers, following the [identifier policy](id-policy.md).

Changes are made in `src/ontology/rheo-edit.owl` through a pull request, checked with `sh run.sh make test` and `sh run.sh make built_checks IMP=false PAT=false MIR=false`, and read by both curators before they are merged. The curators aim to reply to new issues within 5 working days. Definitions and notes were drafted with AI agents under the curators' direction, as CONTRIBUTING.md says. RHEO follows the [OBO Foundry code of conduct](https://obofoundry.org/docs/COC.html).
