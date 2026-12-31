# Identifier policy

This policy covers the identifiers of the Real Health Economics Ontology (RHEO). It was written for release 0.5.1 (21 November 2026).

## Form

- Every RHEO term has an IRI of the form `http://purl.obolibrary.org/obo/RHEO_nnnnnnn`, where `nnnnnnn` is exactly 7 digits. The prefix is `RHEO`, and the short form (CURIE) is `RHEO:nnnnnnn`.
- The number carries no meaning beyond the block it falls in (below). Labels, not identifiers, say what a term is.
- Before 0.5.1, RHEO terms used IRIs of the form `https://healtheconomics.wiki/ontologies/rheo/RHEO_nnnnnnn`. The number did not change when the IRI moved. [`iri-map.tsv`](https://github.com/intelligentparameters/rheo/blob/main/iri-map.tsv) at the repository root gives both forms for every term.

## Blocks by entity type

| Block | Entity type | In use in 0.5.1 |
|---|---|---|
| RHEO_0000001 to RHEO_0999999 | classes | RHEO_0000001 to RHEO_0000179 |
| RHEO_1000001 to RHEO_1999999 | object properties | RHEO_1000001 to RHEO_1000123 |
| RHEO_2000001 to RHEO_2999999 | data properties | RHEO_2000001 to RHEO_2000092 |
| RHEO_3000001 to RHEO_3999999 | datatypes | RHEO_3000001 to RHEO_3000005 |
| RHEO_9000001 to RHEO_9999999 | annotation properties | RHEO_9000001 (retired) |

RHEO_0000000 and the numbers 4000000 to 8999999 are not allocated. A new block needs a curator decision and a change to this page.

## Rules

1. **Never reused.** An identifier, once issued, always means the same term. It is never given to another term, including after the term is made obsolete. From the first release with OBO PURLs, obsolete terms keep their identifiers and are kept in every release (see "Versioning and deprecation" in README.md). The 103 terms withdrawn before that release are not in it, and their numbers are reserved (listed below).
2. **Gaps are reserved.** Numbers inside a block that are below the highest number in use but have no term are reserved and are not issued. In 0.5.1 there are 25 such numbers in the class block, 18 in the object property block and 15 in the data property block. The 25th, RHEO_0000177, was set aside in the audit round 2 fix for a new entity change process that was not made, because that class became obsolete instead. They were not found in any local file from 0.1.1 to 0.5.0, nor in the 0.4.0 files of the healtheconomics-ontologies repository, which four auditors checked on 22 November 2026 (audit round 2); all 292 IDs of 0.4.0 are listed in `iri-map.tsv`. The Zenodo copy of 0.4.0 was not compared separately.
3. **New terms take the next number** above the highest number in use in their block, counting obsolete and retired terms.
4. **Who allocates.** Identifiers are allocated only by the two curators, Darrin Baines (ORCID 0000-0001-9502-4678) and Michelle Ashley (ORCID 0009-0006-0231-3731). A contributor who proposes a term in an issue or a pull request does not choose its number; a curator allocates it before the change is merged.
5. **Recorded ranges.** The ODK identifier range file `src/ontology/rheo-idranges.owl` records the ranges allocated to the curators so that editors such as Protege issue numbers in the right block. It matches this page: each range starts at the first number of its block (RHEO_0000001, 1000001, 2000001, 3000001 and 9000001). The range file keeps the idrange namespace that the ODK 1.6.1 template writes (http://purl.obolibrary.org/obo/ro/idrange/), as other ODK ontologies do; the namespace only names the ranges inside the file and is not a RHEO term.

## Addresses that do not resolve

The edit file imports the uncertainty component and the import modules by IRIs of the form `http://purl.obolibrary.org/obo/rheo/components/rheo-uncertainty.owl` and `http://purl.obolibrary.org/obo/rheo/imports/<name>_import.owl`. These IRIs are used only while editing, where `src/ontology/catalog-v001.xml` maps them to the files in `src/ontology`. They are not released, and under the PURL configuration they would point at the root of the repository, where the files are not, so they do not resolve. Users never need them, because every released product (rheo.owl, rheo-base.owl, rheo-core.owl and rheo-rni.owl) has the component and the imported terms merged in, and rheo-rni.owl imports rheo.owl by its version IRI, which resolves once the release is tagged.

Reserved numbers in 0.5.1 (unused inside the blocks):

- Classes: RHEO_0000007 to 0000009, 0000036 to 0000039, 0000085 to 0000089, 0000132, 0000135 to 0000139, 0000144 to 0000149, 0000177.
- Object properties: RHEO_1000032 to 1000039, 1000064 to 1000069, 1000078, 1000079, 1000108, 1000109.
- Data properties: RHEO_2000038, 2000039, 2000049, 2000052 to 2000059, 2000061, 2000075, 2000078, 2000079.

Numbers of terms retired before the first release with OBO PURLs (103, never to be reused; `iri-map.tsv` says what each one was and what to use instead):

- Classes (18): RHEO_0000001, 0000003, 0000006, 0000045 to 0000047, 0000050, 0000074, 0000076, 0000078, 0000081, 0000107, 0000124, 0000125, 0000128, 0000152, 0000155, 0000159.
- Object properties (2): RHEO_1000091, 1000116.
- Data properties (77): RHEO_2000001 to 2000037, 2000040 to 2000048, 2000050, 2000051, 2000060, 2000062 to 2000074, 2000076, 2000077, 2000080 to 2000092.
- Datatypes (5): RHEO_3000001 to 3000005.
- Annotation properties (1): RHEO_9000001.
