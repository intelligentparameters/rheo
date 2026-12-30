# Real Health Economics Ontology

[//]: # "This file is meant to be edited by the ontology maintainer."

RHEO is an ontology of what is counted, valued and modelled when health and social care are costed and economically evaluated. It is built on BFO 2020 and reuses terms of OGMS, OMRSE, IAO, OBI, COB, STATO, PDRO and TRANS by their own IRIs.

Version 0.5.1, dated 21 November 2026, is a draft for review and has not been released yet. The latest published release is 0.4.0 (https://doi.org/10.5281/zenodo.24057151). Status: alpha (pre-1.0). Terms, definitions and mappings may still change, and the OBO PURLs below do not resolve yet. Comments are welcome on the issue tracker.

## Pages

- [Scope, modelling principles and overlap](scope.md): what RHEO covers and leaves out, how it is modelled, why it is built on BFO, and where its terms sit close to OGMS, OMRSE, OBI and IAO.
- [Worked example](worked-example.md): one fictional chain from a source document through cost and probability estimates to a model result, with the RHEO class of each step.
- [Building on RHEO](building-on-rheo.md): for ontologies that import RHEO, how to import it before the PURLs resolve, move IRIs, replace retired terms and record fields.
- [Identifier policy](id-policy.md): the form of RHEO identifiers, the blocks by entity type and who allocates them.
- [How to cite RHEO](cite.md).
- [How to contribute](contributing.md).
- [Standard ODK workflows](odk-workflows/index.md), for editors.

## Files and addresses

| What | Where |
|---|---|
| Main release | http://purl.obolibrary.org/obo/rheo.owl (also `.obo` and `.json`) |
| Base release | http://purl.obolibrary.org/obo/rheo/rheo-base.owl |
| Lean core | http://purl.obolibrary.org/obo/rheo/rheo-core.owl |
| RNI typology | http://purl.obolibrary.org/obo/rheo/rheo-rni.owl |
| Mappings | http://purl.obolibrary.org/obo/rheo/mappings/rheo-heo.sssom.tsv and http://purl.obolibrary.org/obo/rheo/mappings/rheo-obo.sssom.tsv |
| Repository | https://github.com/intelligentparameters/rheo |
| Issue tracker | https://github.com/intelligentparameters/rheo/issues |
| Homepage | https://healtheconomics.wiki/ontologies/rheo |

The PURLs work only after the OBO Foundry has accepted RHEO and merged its PURL configuration. The repository README describes every file, gives the term counts, and states the versioning, deprecation and maintenance policy.

## Contact

The contact person is Dr Darrin Baines (ORCID 0000-0001-9502-4678). Please use the issue tracker for questions and requests.
