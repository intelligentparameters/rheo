# Scope, modelling principles and overlap

This page states what the Real Health Economics Ontology (RHEO) covers, how it is modelled, why it is built on the Basic Formal Ontology (BFO), and where its terms sit close to terms of other OBO ontologies. It describes release 0.5.1 (21 November 2026), with the changes of the audit round 2 fix of 22 November 2026 and of audit round 3 (10 December 2026). The RNI typology is part of rheo.owl. The term counts are kept in one place, the "Counts" section of [README.md](https://github.com/intelligentparameters/rheo/blob/main/README.md#counts).

## Scope

RHEO represents what is counted, valued and modelled when health and social care are costed and economically evaluated.

In scope:

- Care processes and the resources they use, with the roles, settings and workforce involved.
- Resource use, costing, prices, payment mechanisms and payments, and the claims made for payment.
- The directives that set or inform what is paid for and at what price, such as tariffs, price agreements, list prices, health technology assessment recommendations, funding rules, benefit packages and budgets.
- Records of health states and transitions, and of outcome valuation, such as utility measurement records and records of quality-adjusted life years (QALYs) and disability-adjusted life years (DALYs). A QALY record holds the QALYs accrued by a person or a group over a stated period. The QALY as a general measure is a concept of the Health Economics Ontology (HEO), not a RHEO class.
- The chain from records through estimates and modelling assumptions to the parameters, runs and results of economic models, so that a model result can be traced back to the evidence or assumption behind each input.
- Greenhouse gas emissions attributed to the resources used in care, as emission factor estimates and emissions records (RHEO_0000105, RHEO_0000106), because some costing studies and economic evaluations report the carbon footprint of care beside its cost.
- The replacement, novation and innovation (RNI) typology of recorded state transitions, kept in its own component file and merged into rheo.owl.
- Descriptions of uncertainty about estimates and assumed values, and of the dependence between uncertain quantities, as used in probabilistic sensitivity analysis (the uncertainty component, included in rheo.owl).
- Health-related behaviour (RHEO_0000061), as the process that interventions such as behavioural support sessions aim to change, whose change is counted as an outcome.
- Infection transmission (RHEO_0000060), as the process that transmission models count when the effects of vaccination and other public health programmes are modelled.
- Death, as the boundary that ends time in a model or a record and from which years of life lost are counted. RHEO uses life-death temporal boundary (UBERON_0035944) for it and has no term of its own. UBERON issue 3488 discusses the future of that term, and RHEO follows it.
- Clinical events (RHEO_0000170), such as a stroke or an admission, as occurrences to which probability and rate estimates refer. Since audit round 3 (10 December 2026) the terms for those estimates and for the kinds of occurrence they concern (health event type specification and its relations) name clinical events, state changes such as disease progression, and death side by side, because clinical event leaves out the last two since 0.5.1.

Out of scope:

- Diseases, disorders and clinical findings.
- Drugs and devices as such. Medicinal product is held only as a resource that is used and paid for.
- General statistical methods. RHEO reuses STATO for the statistical measures and estimates it needs.
- The descriptive vocabulary of health economics, which is held in HEO. HEO is a SKOS concept scheme published on HealthEconomics.wiki and is not proposed to the OBO Foundry.
- Record fields such as dates, amounts, units and codes. They are kept in the RHEO application profile (profile/), which is released with RHEO but is not one of its OBO products.

Intended users are health technology assessment analysts, health economists who build or check economic models, and data services that hold costing, payment and resource-use data.

## Why RHEO is built on BFO

RHEO uses BFO 2020 (ISO/IEC 21838-2) as its upper level for two reasons that come from what RHEO has to do.

1. **Reuse by identifier.** RHEO takes encounters from OGMS, roles, income and financial transactions from OMRSE, information entities from IAO, data transformations and study designs from OBI, planned processes from COB, prevalence and distribution parameters from STATO and transmission from TRANS. All of these are built on BFO. A term can be reused by its own IRI, as a parent, only if the reusing ontology shares that upper level. Without BFO, RHEO would have to copy or map these terms instead of using them.
2. **The thing and the information about it.** Health economic evidence depends on keeping apart what happens (a hospital stay, a payment, a person's change of health) from the records, estimates and models that describe it. BFO separates processes, which occur, from generically dependent continuants such as information content entities, which are about something. This is the split RHEO needs between a care process and its record, between a payment process and a payment record, and between a model state and the state of a real person. It is also what lets RHEO describe a source that is later corrected or retracted, or a model result about events that have not happened, without treating the document or the result as the event.

Every RHEO class sits under a BFO 2020 class, either directly or through a parent from IAO, OBI, COB, OGMS, OMRSE, STATO or TRANS. The table shows the direct parents of the 135 live classes, counted from the edit files on 31 December 2026. A class with two parents is counted once for each parent from another ontology; classes whose only parents are RHEO classes are not counted. The table is generated from the edit files by a script, not counted by hand.

| Direct parent from | Live RHEO classes | Parents used (number of classes) |
|---|---|---|
| IAO | 60 | data entity (20), directive information entity (16), information content entity (14), measurement datum (5), document (3), data collection (1), plan specification (1) |
| BFO | 15 | process (8), object aggregate (3), site (2), material entity (1), role (1) |
| OBI | 10 | data transformation (9), study arm design (1) |
| COB | 9 | planned process (8), completely executed planned process (1) |
| OMRSE | 6 | categorization scheme (2), caregiver role (1), financial transaction (1), financial valuation process (1), payer role (1) |
| OGMS | 5 | health care encounter (2), health care process (2), health care process assay (1) |
| STATO | 1 | probability distribution parameter (1) |
| TRANS | 1 | transmission process (1) |

## Modelling principles

### The thing and the information about it

Real entities and processes are kept apart from the information entities that describe, measure, estimate or model them. An information entity is never in the same class as its subject, and a relation states what it is about.

### Process and record

A process is something that happens. A record is a data entity that says it happened, with amounts, dates and parties. A payment process (under OMRSE financial transaction) is the transfer of money, and a payment record is the data entity that records it. A health care claim is a data entity submitted to a payer as a request for payment; it is not a payment record, because a claim can be denied or paid in part. A resource use record (a measurement datum) records the quantity of a resource used in care. A costing process (under OMRSE financial valuation process) attaches a money value, from a stated perspective, to recorded resource use, care processes, lost paid work time or other cost records, and produces cost records. RHEO has no class for cost as such, because the idea of cost belongs to HEO. It holds records and estimates of cost instead. A payment is not a cost either: what a payer paid under a tariff can differ from the cost of the resources used, so payment records and cost records are separate classes.

### Specification and realised process

A specification states what should happen or what is to be counted, and the process is what happens. An evaluated intervention specification is the plan of an option compared in an economic evaluation, and the care given is a health care process. A transition specification states which moves between states a model or a classification scheme allows, while a state change process is an entity actually moving from one state to another. A trial arm specification is a plan, and an allocation record records who was allocated to it.

### Model state and patient state

A model state is a state description inside an economic model, such as "progressed disease" in a cohort model. A health state description describes the state of a real person. They are separate classes under state description, and the relation *model state represents* links a model state to the state it approximates. A person's observed state is held in a state observation.

### Estimate and assumption

An economic evaluation estimate is a data entity that gives a single value for a quantity used as an input to an economic evaluation. It may be a statistical estimate, a published price or a forecast. A modelling assumption is a value or condition adopted without direct estimation from data, with its justification. The two classes are disjoint. A parameter assignment records that, in a given model version, an economic model parameter takes the value of one estimate or one assumption.

### One asserted parent

Each RHEO class aims to have one asserted parent. A second asserted parent is allowed only when it comes from an OBO ontology, and every class with two parents is listed with its reason in [`src/ontology/multiple-parents.tsv`](https://github.com/intelligentparameters/rheo/blob/main/src/ontology/multiple-parents.tsv). No class has three. In 0.5.1 the list has 7 classes, and every class with two asserted parents is on it. The ODK build checks the rule with the SPARQL check src/sparql/rheo-multiple-parents-violation.sparql, whose list of allowed classes is kept in step with multiple-parents.tsv.

### Reuse before new terms

RHEO uses terms of other ontologies by their own IRIs and does not redefine them. Terms come in through ODK import modules built from pinned source releases. No RHEO class is declared equivalent to a class of another ontology. Where another ontology has a term close to a RHEO term but RHEO does not use it as a parent, the link is a row in `mappings/rheo-obo.sssom.tsv` or an editor note. RHEO keeps its own term only where its meaning differs, says how in an editor note or a mapping row, and asks the other ontology for a term when the term belongs there.

### Definitions

Each definition is written as genus and differentia ("A [parent] that [difference]") and cites, with IAO_0000119, a published source, with an editor note that records what was read. In 0.5.1 all 238 live terms have such a note. 20 record that a cited source was read as an abstract only, 29 cite a term of another ontology, the 4 RNI transition record classes rest on Baines 2008, read on 31 December 2026, and 12 terms wait for a curator to read a source. CONTRIBUTING.md gives the rules and the details.

## Application profile

RHEO holds classes and relations. The fields of a record, such as amounts, units, dates, codes and labels, are kept in the RHEO application profile in profile/ (decision of the curators, 22 November 2026). The profile is a set of SHACL shapes with its own small vocabulary in the namespace http://purl.obolibrary.org/obo/rheo/profile#. It reuses OBI has value specification and has specified numeric value for the value of a data item, STATO classes for standard errors, correlations, covariances and distributions, DCMI date issued, and XSD date, duration and year types. It is released with RHEO under the same licence but is not one of its OBO products. For the 76 data properties withdrawn in the audit round 2 fix and the 5 datatypes, `iri-map.tsv` names the profile term to use instead. One more data property, is absorbing (RHEO_2000068), was withdrawn in 0.3.0, so RHEO has no data property left.

## Overlap with OGMS, OMRSE, OBI, STATO and IAO

Each row names a term of another ontology that is close to a RHEO term, what RHEO does with it, and why a RHEO term is kept. "Subclasses" means the RHEO class has the other term as an asserted parent. "Maps" means a row in `mappings/rheo-obo.sssom.tsv`. The issue links are filled in once the issues are opened on the other ontologies' trackers.

### OGMS

| Nearby term | RHEO term | What RHEO does | Why a RHEO term is kept | Issue |
|---|---|---|---|---|
| OGMS_0000097 health care encounter | RHEO_0000171 emergency department attendance, RHEO_0000048 health care consultation | Subclasses | The OGMS term is the parent. The RHEO subclasses are the units that costing schedules count. | not needed |
| OGMS_0000100 inpatient encounter | RHEO_0000046 inpatient stay (retired) | Reuses. The RHEO term was retired and `iri-map.tsv` names the OGMS term as its replacement (decision of the curators, 22 November 2026) | No RHEO term is kept. Once RHEO kept the overnight meaning of A System of Health Accounts 2011, its inpatient stay meant the same as the OGMS term. RHEO has no class for day cases. | information only (OGMS issue, point 1) |
| OGMS_0000101 emergency department encounter | RHEO_0000171 emergency department attendance | Maps (closeMatch) | OGMS defines the encounter by the need for immediate attention. Costing data count it by place: any attendance at an emergency department before or without admission. | ISSUE LINK TO ADD (OGMS issue, point 2) |
| OGMS_0000099 outpatient encounter | RHEO_0000048 health care consultation | Neither, for now | The OGMS term's definition is the placeholder "TODO". RHEO's health care consultation also covers primary care and community settings and consultations by telephone or video. RHEO will align once OGMS defines the term. | ISSUE LINK TO ADD (OGMS issue, point 3) |
| OGMS_0000096 health care process | RHEO_0000052 care episode, RHEO_0000053 behavioural support session | Subclasses | The OGMS term is the parent. RHEO_0000052 is also mapped to OGMS_0000097, since a care episode can join several encounters. | not needed |
| OGMS_0000108 health care process assay | RHEO_0000049 diagnostic testing process | Subclasses | The OGMS term is the parent. | not needed |
| OGMS_0000096 health care process | RHEO_0000169 health or social care referral | Neither. Referral is placed under COB_0000082 planned process | The OGMS term requires direct treatment, diagnosis or prevention. A referral is a request for a provider or service to assess or care for a person, which can be accepted or rejected, and is often made by the person on their own behalf. RHEO_0000051 patient transport is placed the same way. OGMS may prefer a different placement. | ISSUE LINK TO ADD (OGMS issue, point 4) |

### OMRSE

| Nearby term | RHEO term | What RHEO does | Why a RHEO term is kept | Issue |
|---|---|---|---|---|
| OMRSE_00000095 payer role | RHEO_0000040 health care payer role | Subclasses | The OMRSE term has no textual definition. RHEO's role is realised in paying for health care, social care or the insurance that covers it. RHEO_0000040 was labelled payer role until 0.5.0 and was relabelled to avoid a duplicate label. | ISSUE LINK TO ADD (OMRSE issue A) |
| OMRSE_00000095 payer role, OMRSE_00000257 insurance company, OMRSE_00000096 party to an insurance policy | RHEO_0000163 third-party payer role (under RHEO_0000040, itself under OMRSE_00000095) | Subclasses (through RHEO_0000040). Not mapped to OMRSE_00000257 or OMRSE_00000096 | RHEO_0000163 adds one level under health care payer role: a payer role borne by an organisation other than the provider, realised in paying for care that other people receive. OMRSE_00000257 is an organisation (an insurance organization), not a role, so it can bear this role but is not the role. OMRSE_00000096 is a role under party to a legal agreement and has no definition; a third-party payer need not be party to an insurance policy (a public body or an employer can bear the role). | ISSUE LINK TO ADD (OMRSE issue A, second point) |
| OMRSE_00000225 health care claim data set, OMRSE_00000226 health care billing data set | RHEO_0000162 health care claim | Maps (relatedMatch, a row in `mappings/rheo-obo.sssom.tsv` since 21 November 2026). The editor note names OMRSE_00000225 | No class for a single claim was found in the imported ontologies. OMRSE_00000225 is a data set whose members are adjudicated claims, and OMRSE_00000226 a data set of billing data. RHEO_0000162 is one claim, from the moment it is submitted, whether it is later denied, paid in part or paid in full. RHEO would use an OMRSE term for a single claim if OMRSE prefers to hold one. | ISSUE LINK TO ADD (OMRSE issue B, point 5) |
| OMRSE_00000089 contract | RHEO_0000174 price agreement | Maps (relatedMatch). It was a second parent until 31 December 2026 | OMRSE defines contract as a document recording a legally binding agreement, and not every price agreement is legally binding. | not needed |
| OMRSE_00000238 financial transaction | RHEO_0000059 payment process | Subclasses | The RHEO class covers only payments for health care, for social care or for insurance that covers them (narrowed on 31 December 2026). If OMRSE would rather hold it, RHEO will use the OMRSE term. | ISSUE LINK TO ADD (OMRSE issue B, point 2) |
| OMRSE_00000929 household income | RHEO_0000159 household income record (retired) | Reuses: the RHEO term was retired and `iri-map.tsv` names the OMRSE term as its replacement | The RHEO term duplicated the OMRSE term and was withdrawn. | information only (OMRSE issue B, point 3) |
| OMRSE_00002059 caregiver role | RHEO_0000041 informal carer role | Subclasses | RHEO's role is narrower: it is borne by a person and realised in providing unpaid care because of illness, disability or frailty. The OMRSE definition does not mention payment. | ISSUE LINK TO ADD (OMRSE issue B, point 4) |
| OMRSE_00000240 financial valuation process | RHEO_0000073 costing process | Subclasses | RHEO's costing process values resource use, care processes and lost paid work time from a stated perspective and produces cost records. | not planned |
| OMRSE_00000262 categorization scheme | RHEO_0000110 classification scheme, RHEO_0000065 classification scheme version | Subclasses (since the audit round 2 fix for the scheme, so that the scheme and its versions are siblings) | The RHEO class is a fixed, identified set of mutually exclusive and jointly exhaustive state descriptions used to classify persons or other entities at a time. OMRSE's term is the general kind. | not planned |
| OMRSE_00000146 employment process, OMRSE_00000077 job role | RHEO_0000056 paid work process | Neither. Paid work process sits under COB planned process beside employment process, and is mapped to it (relatedMatch) | Employment process is an employer providing wages or salary under an agreement. Paid work process is the work itself, which also covers self-employed work for profit, and self-employed work realizes no job role. | ISSUE LINK TO ADD (OMRSE issue B) |
| OMRSE_00000239 payment of debt | RHEO_0000059 payment process, RHEO_0000160 out-of-pocket payment | Maps (relatedMatch for payment process, broadMatch for out-of-pocket payment) | Payment of debt does not cover payments made in advance, such as an insurance premium. | ISSUE LINK TO ADD (OMRSE issue B) |
| OMRSE_00000091 insurance policy, OMRSE_00000092 insured party role, OMRSE_00000097 enrollment start date, OMRSE_00000084 enrollment end date | RHEO_0000104 insurance enrolment record | Maps (relatedMatch to the policy and the role). The dates are fields of the application profile | The OMRSE terms are a policy, a role and temporal regions, not a record of one person's enrolment. | not planned |
| OMRSE_00000102 health care facility | RHEO_0000042 care setting | Neither. Care setting stays a BFO site (decision of 0.3.0, recorded in the editor note) | A setting is the physical place where care is given, including a person's home, and one facility can hold many settings. Remote delivery is a feature of the encounter, not a setting. Where a record needs the building, RHEO reuses the OMRSE term and relates the setting to it. | not planned |

### OBI

| Nearby term | RHEO term | What RHEO does | Why a RHEO term is kept | Issue |
|---|---|---|---|---|
| OBI_0200000 data transformation | RHEO_0000150 unit cost valuation process, RHEO_0000151 cost aggregation process, RHEO_0000178 cost adjustment process, RHEO_0000153 cost comparison process, RHEO_0000154 cost estimation process, RHEO_0000167 capital cost annualisation process, RHEO_0000157 discounting process | Subclasses (for all but RHEO_0000157, as a second parent beside RHEO_0000073 costing process, listed in multiple-parents.tsv) | Each is a step of costing or economic evaluation that turns input records into cost records or, for discounting, into present values of cost or outcome records. OBI holds data transformations in general, not these steps. | not planned |
| OBI_0003705 study arm design | RHEO_0000099 trial arm specification | Subclasses | The RHEO class is the arm of a trial as used in economic evaluation, to which an allocation record refers. | not planned |
| OBI_0001964 decision-theoretic analysis objective | RHEO_0000025 decision problem specification | Maps (closeMatch) | RHEO's decision problem also fixes the population, perspective, setting and time horizon of an economic evaluation. | not planned |
| OBI_0200000 data transformation | RHEO_0000091 quality-adjusted life year calculation process, RHEO_0000115 case-mix grouping process | Subclasses (since the audit round 2 fix, like the costing steps) | Each turns input records into an output record, a quality-adjusted life year record or a case-mix group assignment. | not planned |
| OBI_0600015 group assignment | RHEO_0000100 allocation record | Uses in an axiom (the record is the specified output of a group assignment) and maps (relatedMatch) | OBI has the process of assigning a participant to a group but not the record of one allocation. | not planned |
| OBI_0500026 eligibility criterion | RHEO_0000004 population specification | Maps (relatedMatch) | The RHEO class states the whole population a decision or estimate concerns, which can combine several criteria with a setting and a time. | not planned |
| OBI_0000181 population | RHEO_0000118 member group | Maps (relatedMatch) | The RHEO class is a group whose members are in a stated state at a time. Whether it should be remodelled as an OBI population is open (audit item B17). | not planned |

### STATO

| Nearby term | RHEO term | What RHEO does | Why a RHEO term is kept | Issue |
|---|---|---|---|---|
| STATO_0000599 point estimate | RHEO_0000011 economic evaluation estimate | Maps (relatedMatch). It was the parent until 31 December 2026 | STATO defines a point estimate by the population parameter it evaluates. RHEO also counts published prices, exchange rates and forecasts, which evaluate none. | not planned |
| STATO_0000742 probability distribution parameter | RHEO_0000140 distribution parameter specification | Subclasses | The RHEO class gives one named parameter and its value. | not planned |
| STATO_0000225 probability distribution, STATO_0000562 standard error of estimate | RHEO_0000019 uncertainty specification | Maps (relatedMatch). The application profile writes distributions and standard errors as STATO-typed parts | The RHEO class can state a distribution, a standard error or an interval. | STATO issue to draft |
| STATO_0000142 correlation coefficient, STATO_0000301 covariance, STATO_0000525 covariance matrix | RHEO_0000142 correlation specification, RHEO_0000141 joint uncertainty specification | Maps (relatedMatch). The profile writes coefficients and covariances as STATO-typed parts | The RHEO classes state which quantities a correlation or joint distribution covers, not only its value. | STATO issue to draft |
| STATO_0000535 sampling from a probability distribution | RHEO_0000143 probabilistic analysis draw set | Maps (relatedMatch) | The RHEO class is the set of values drawn, not the sampling process. | not planned |
| STATO_0000672 event rate | RHEO_0000017 event rate estimate | Maps (relatedMatch) | The RHEO class is an estimate of the rate of clinical events, state changes or deaths of a stated kind, used as a model input. | not planned |

### IAO

IAO supplies the general information entity types under which most RHEO records and directives sit. RHEO does not duplicate any IAO term: no IAO term in the pinned IAO release has the label of a live RHEO term (checked on 21 November 2026). The RHEO classes are kinds of IAO entities that are specific to costing and economic evaluation.

| Nearby term | RHEO terms (examples) | What RHEO does | Why a RHEO term is kept | Issue |
|---|---|---|---|---|
| IAO_0000027 data entity | RHEO_0000172 cost record, RHEO_0000077 payment record, RHEO_0000162 health care claim, RHEO_0000092 quality-adjusted life year record, RHEO_0000032 model result | Subclasses | Each record type has its own content (amount, currency, price year, period, party) and its own disjointness with the other record types. | not needed |
| IAO_0000033 directive information entity | RHEO_0000075 health care tariff, RHEO_0000109 funding rule, RHEO_0000083 health technology assessment recommendation, RHEO_0000165 health care budget, RHEO_0000166 internal reference pricing rule | Subclasses | Each states what is paid for, at what price or within what limit, which IAO does not cover. | not needed |
| IAO_0000109 measurement datum | RHEO_0000071 resource use record, RHEO_0000090 utility measurement record, RHEO_0000079 stock measurement, RHEO_0000080 flow measurement | Subclasses | As above, domain-specific kinds. | not needed |
| IAO_0000310 document | RHEO_0000022 evidence source document, RHEO_0000023 correction notice, RHEO_0000024 retraction notice | Subclasses | Needed to trace evidence used in a model back to a source that may later be corrected or retracted. | not needed |
| IAO_0000104 plan specification, IAO_0001000 data collection, IAO_0000030 information content entity | RHEO_0000026 evaluated intervention specification, RHEO_0000035 evidence dataset, RHEO_0000027 economic model, RHEO_0000020 modelling assumption | Subclasses | As above. | not needed |

### Other ontologies RHEO reuses

STATO supplies prevalence (STATO_0000412), which RHEO uses as it is, and the parent of RHEO_0000140 distribution parameter specification. UBERON supplies life-death temporal boundary (UBERON_0035944), which RHEO uses in place of its former death (RHEO_0000063). COB supplies planned process, the parent of RHEO processes that are not health care processes in the OGMS sense, such as RHEO_0000051 patient transport, RHEO_0000054 social care process and RHEO_0000169 health or social care referral. TRANS supplies the second parent of RHEO_0000060 infection transmission. PDRO supplies drug dispensing process (PDRO_0000100), which RHEO uses in place of its former medicine dispensing (RHEO_0000050). DRON drug product (DRON_00000074) and GEO geographical region (GEO_000000372) are close to RHEO_0000044 medicinal product and RHEO_0000116 geographic area and are mapped (relatedMatch), not reused, because DRON drug product requires a therapeutic or psychoactive effect and GEO geographical region is a material entity while RHEO geographic area is a site. BCIO health-related behaviour (BCIO_050437), which ADDICTO imports, is broader than RHEO_0000061 health-related behaviour, because it also covers behaviour that affects the health of others, and is mapped (broadMatch); BCIO is not an OBO library ontology. The open questions for STATO, COB and TRANS are smaller and are not yet drafted as issues.

### Close terms in ontologies RHEO does not import

These ontologies hold terms near the subject of RHEO. RHEO does not import them. The links are rows in `mappings/rheo-obo.sssom.tsv` unless the table says otherwise.

| Ontology | Closest terms | RHEO terms | Why a RHEO term is kept |
|---|---|---|---|
| OPMI | electronic health cost record, medical episode, outpatient visit, emergency room visit | RHEO_0000172 cost record, RHEO_0000052 care episode, RHEO_0000048 health care consultation, RHEO_0000171 emergency department attendance | OPMI describes health records and the tables of the OMOP data model. RHEO adds the perspective, price year and costing process behind a cost, and the units of care that costing schedules count. |
| SCDO | Quality-Adjusted Life Year (QALY) | RHEO_0000092 quality-adjusted life year record | SCDO names the measure. RHEO records the QALYs accrued by a person or a group. |
| CMEO | clinical event record, is record of | RHEO_0000170 clinical event, RHEO_1000041 records process | CMEO describes the records of clinical studies. RHEO holds the event itself, and will suggest one shared relation to RO. |
| GSSO | health personnel | RHEO_0000097 health workforce | GSSO names the persons, RHEO the group they form. |
| MAXO | diagnostic procedure | RHEO_0000049 diagnostic testing process | The meanings are close. RHEO places the class under an OGMS parent, beside the other care processes it costs. |
| APOLLO_SV | simulation terms | RHEO_0000031 model run | APOLLO_SV describes epidemic simulators. RHEO covers any economic model. |
| NCIT | about twenty concepts, such as Out of Pocket Payment | RHEO_0000160 out-of-pocket payment and others | NCIT is a terminology and is used for mappings only. |

### Sibling ontologies by the same authors

RHEO belongs to a family of ontologies by the same authors, published in the GitHub repository intelligentparameters/healtheconomics-ontologies. Only RHEO is proposed to the OBO Foundry. Two of them border RHEO closely. HEIRO, the Health Economics Institutions and Rules Ontology, holds the institutions of health economics and HTA, meaning the rules that shape the options open to decision makers, with the provisions, dated guidance versions and issuing bodies behind them; RHEO holds only the directives that set what is paid for and at what price (tariffs, price agreements, recommendations, funding rules, budgets), as information entities used in costing, and not the institutions or the guidance that states them. OHEO, the Outcomes Health Economics Ontology, holds health outcomes as they are specified, measured and valued, with instruments, value sets and reference cases; RHEO holds only the records of outcome valuation that economic evaluations count (utility measurement, QALY and DALY records) and the estimates made from them.

## Deprecation and maintenance

The deprecation policy and the maintenance statement are in [README.md](https://github.com/intelligentparameters/rheo/blob/main/README.md#versioning-and-deprecation). The identifier policy is in [id-policy.md](id-policy.md).
