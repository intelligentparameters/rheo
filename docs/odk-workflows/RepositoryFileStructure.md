# Repository structure

The main kinds of files in the repository:

1. Release files
2. Imports
3. [Components](#components)

## Release files
Release file are the file that are considered part of the official ontology release and to be used by the community. A detailed description of the release artefacts can be found [here](https://github.com/INCATools/ontology-development-kit/blob/master/docs/ReleaseArtefacts.md).

## Imports
Imports are subsets of external ontologies that contain terms and axioms you would like to re-use in your ontology. These are considered "external", like dependencies in software development, and are not included in your "base" product, which is the [release artefact](https://github.com/INCATools/ontology-development-kit/blob/master/docs/ReleaseArtefacts.md) which contains only those axioms that you personally maintain.

These are the current imports in RHEO

| Import | URL | Type |
| ------ | --- | ---- |
| omo | http://purl.obolibrary.org/obo/omo/releases/2026-09-25/omo.owl | slme |
| bfo | http://purl.obolibrary.org/obo/bfo/2020/bfo-core.owl | custom |
| ro | http://purl.obolibrary.org/obo/ro/releases/2026-09-04/ro.owl | slme |
| iao | http://purl.obolibrary.org/obo/iao/2026-03-30/iao.owl | slme |
| obi | http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl | slme |
| stato | http://purl.obolibrary.org/obo/stato/releases/2026-04-20/stato.owl | custom |
| omrse | http://purl.obolibrary.org/obo/omrse/releases/2026-09-03/omrse.owl | slme |
| ogms | http://purl.obolibrary.org/obo/ogms/2021-08-19/ogms.owl | custom |
| cob | https://raw.githubusercontent.com/OBOFoundry/COB/ee7ce04dc88ab52e8779c2db270956756405d30b/cob.owl | slme |
| pdro | https://raw.githubusercontent.com/OpenLHS/PDRO/123d75e1af605395071b947d1793bd4ea72f20a3/pdro.owl | custom |
| trans | http://purl.obolibrary.org/obo/trans/releases/2026-03-13/trans.owl | slme |
| ncbitaxon | https://github.com/obophenotype/ncbitaxon/releases/download/v2026-11-09/taxslim.owl | minimal |
## Components
Components, in contrast to imports, are considered full members of the ontology. This means that any axiom in a component is also included in the ontology base - which means it is considered _native_ to the ontology. While this sounds complicated, consider this: conceptually, no component should be part of more than one ontology. If that seems to be the case, we are most likely talking about an import. Components are often not needed for ontologies, but there are some use cases:

1. There is an automated process that generates and re-generates a part of the ontology
2. A part of the ontology is managed in ROBOT templates
3. The expressivity of the component is higher than the format of the edit file. For example, people still choose to manage their ontology in OBO format (they should not) missing out on a lot of owl features. They may choose to manage logic that is beyond OBO in a specific OWL component.

These are the components in RHEO

| Filename | URL |
| -------- | --- |
| rheo-uncertainty.owl | None |
