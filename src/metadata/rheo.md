---
layout: ontology_detail
id: rheo
title: Real Health Economics Ontology
contact:
  email: darrin.baines@intelligentparameters.com
  label: Darrin Baines
  github: darrinbaines
  orcid: 0000-0001-9502-4678
description: An ontology of what is counted, valued and modelled when health and social care are costed and economically evaluated.
domain: health
homepage: https://healtheconomics.wiki/ontologies/rheo
repository: https://github.com/intelligentparameters/rheo
tracker: https://github.com/intelligentparameters/rheo/issues
license:
  url: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
preferredPrefix: RHEO
ontology_purl: http://purl.obolibrary.org/obo/rheo.owl
products:
  - id: rheo.owl
    title: RHEO
    description: The main release. Every RHEO term, including the uncertainty module and the replacement, novation and innovation typology, with the parts of the imported ontologies that RHEO uses.
    ontology_purl: http://purl.obolibrary.org/obo/rheo.owl
  - id: rheo.obo
    title: RHEO in OBO format
    description: The main release in OBO format. Most OWL axioms other than subclass and relation axioms cannot be held in OBO format and are left out.
    ontology_purl: http://purl.obolibrary.org/obo/rheo.obo
  - id: rheo.json
    title: RHEO in OBO Graphs JSON
    description: The main release in OBO Graphs JSON.
    ontology_purl: http://purl.obolibrary.org/obo/rheo.json
  - id: rheo/rheo-base.owl
    title: RHEO base
    description: RHEO's own axioms only, without the terms of other ontologies (ODK base file).
    ontology_purl: http://purl.obolibrary.org/obo/rheo/rheo-base.owl
  - id: rheo/rheo-base.obo
    title: RHEO base in OBO format
    description: The base release in OBO format.
    ontology_purl: http://purl.obolibrary.org/obo/rheo/rheo-base.obo
  - id: rheo/rheo-base.json
    title: RHEO base in OBO Graphs JSON
    description: The base release in OBO Graphs JSON.
    ontology_purl: http://purl.obolibrary.org/obo/rheo/rheo-base.json
dependencies:
  - id: bfo
  - id: ro
  - id: iao
  - id: obi
  - id: cob
  - id: stato
  - id: omrse
  - id: ogms
  - id: pdro
  - id: trans
  - id: ncbitaxon
  - id: uberon
  - id: omo
taxon:
  id: NCBITaxon:9606
  label: Homo sapiens
tags:
  - health economics
  - costing
  - economic evaluation
activity_status: active
---

RHEO, the Real Health Economics Ontology, represents what is counted, valued and modelled when health and social care are costed and economically evaluated. It covers the care processes and resources that are counted, with the roles, settings and workforce involved; resource use, costing, prices, payment mechanisms, claims and payments; the directives that decide what is paid for (tariffs, price agreements, health technology assessment recommendations, funding rules, budgets and benefit packages); records of health states, transitions and outcome valuation (utility, QALY and DALY records); and the chain of provenance from records through estimates and modelling assumptions to the parameters, runs and results of economic models. It also holds the things that economic evaluations count or model beside costs, namely greenhouse gas emissions attributed to care, descriptions of uncertainty about estimates, health-related behaviour, infection transmission, death and clinical events.

RHEO is built on BFO 2020 and reuses terms of other OBO ontologies by their own IRIs, health care encounters from OGMS, roles, income and financial transactions from OMRSE, information entities from IAO, data transformations and study designs from OBI, planned processes from COB, statistical estimates from STATO, drug dispensing from PDRO and transmission from TRANS. Where a term belongs in one of those ontologies, RHEO asks for it there rather than keep its own.

Out of scope are diseases and clinical findings, drugs and devices as such (medicinal product is held only as a resource that is used and paid for), general statistical methods, record fields such as amounts, dates and codes, which are held in the RHEO application profile, and the descriptive vocabulary of health economics, which is held in the Health Economics Ontology (HEO), a SKOS concept scheme that is not proposed to the OBO Foundry. RHEO links to HEO concepts and to terms of other ontologies are published as two SSSOM mapping files in the repository's mappings folder.

The intended users are health technology assessment analysts, health economists who build or check economic models, and data services that hold costing, payment and resource-use data.

The scope, modelling principles, the reasons for building on BFO and the overlap with OGMS, OMRSE, OBI, STATO and IAO are set out in [docs/scope.md](https://github.com/intelligentparameters/rheo/blob/main/docs/scope.md). RHEO is maintained by Intelligent Parameters Ltd.
