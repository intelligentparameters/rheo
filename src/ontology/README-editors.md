These notes are for the EDITORS of rheo

This project was created using the [ontology development kit](https://github.com/INCATools/ontology-development-kit). See the site for details.

For more details on ontology management, please see the 
[OBO Academy Tutorials](https://oboacademy.github.io/obook/), the
[OBO tutorial](https://github.com/jamesaoverton/obo-tutorial) or the [Gene Ontology Editors Tutorial](https://go-protege-tutorial.readthedocs.io/en/latest/)

This documentation has been superceded by the ODK automatic documentation, which you can
activate by adding:

```
documentation:
  documentation_system: mkdocs
```

to your Makefile and running:

```
sh run.sh make update_repo
```
(Unix)

```
run.bat make update_repo
```
(Windows)

## RHEO: the RNI edit file on a fresh clone

`rheo-rni-edit.owl` imports the main release by its version IRI, and `catalog-v001.xml` points that IRI at `src/ontology/rheo.owl`, which is a build product and is not committed. On a fresh clone, build the release first (`sh run.sh make prepare_release`) before opening `rheo-rni-edit.owl` in Protege or running ROBOT on it. The committed copy at the repository root, `rheo.owl`, is the same file once the release has been built.
