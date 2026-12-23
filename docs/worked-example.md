# Worked example

This page follows one chain through the RHEO example data, from a source document to a model result. It shows which RHEO class each record belongs to and how the records are linked.

**The data are fictional.** The disease (Merrow's disease), the medicine (zelvatrine), the studies and every number are invented to show how RHEO is used. They describe no real product, study or decision. The records come from `tests-odk/examples/rheo-example-u017.ttl`, and the page is written from that file and the 0.5.1 release of `rheo.owl` by a script, so no value was typed by hand.

The example file uses the test harness IRIs of the form https://healtheconomics.wiki/ontologies/rheo/RHEO_nnnnnnn. On this page each term is given by its OBO PURL, which has the same number. Fields such as price year, source location and estimation method are fields of the RHEO application profile (`rheop:`), not RHEO terms.

This example starts at a published cost schedule. It has no resource use records (RHEO:0000071); the scenario files in `tests-odk/examples/scenarios/`, such as `s02-hospital-episode.ttl` and `s08-cohort-to-model.ttl`, show them.

## 1. The source document

The cost schedule is a source document. The estimate below names it as its source, with the line it came from.

- **S002**, National cost schedule 2024 (fictional)
  - Class: evidence source document ([RHEO:0000022](http://purl.obolibrary.org/obo/RHEO_0000022))

Links:

  - C004 *taken from source* ([RHEO:1000025](http://purl.obolibrary.org/obo/RHEO_1000025)) S002

## 2. A unit cost estimate

The unit cost is an estimate about a kind of care process, here an emergency admission. It is not a property of any one admission.

- **C004**, Unit cost of an emergency admission, 2024 prices (C004)
  - Class: unit cost estimate ([RHEO:0000014](http://purl.obolibrary.org/obo/RHEO_0000014))
  - Value in the example: 3410.0 (GBP per admission)
  - Profile field rheop:priceYear: 2024
  - Profile field rheop:sourceLocation: Schedule line NEL-14
  - Profile field rheop:estimationMethod: National average unit cost
- **CT_admission**, Emergency hospital admission for Merrow's disease (care process type)
  - Class: care process type specification ([RHEO:0000122](http://purl.obolibrary.org/obo/RHEO_0000122))

Links:

  - C004 *concerns costed item type* ([RHEO:1000004](http://purl.obolibrary.org/obo/RHEO_1000004)) CT_admission

## 3. A derived estimate

The 2025 cost is derived from the 2024 cost and an inflation ratio. Both inputs are named, so the derivation can be checked.

- **X001**, Hospital pay and prices inflation, 2024 to 2025 (X001)
  - Class: economic evaluation estimate ([RHEO:0000011](http://purl.obolibrary.org/obo/RHEO_0000011))
  - Value in the example: 1.031 (index ratio)
  - Profile field rheop:sourceLocation: Table 1
  - Profile field rheop:estimationMethod: Ratio of the 2025 to the 2024 index
- **C005**, Unit cost of an emergency admission, inflated to 2025 prices (C005)
  - Class: unit cost estimate ([RHEO:0000014](http://purl.obolibrary.org/obo/RHEO_0000014))
  - Value in the example: 3515.7 (GBP per admission)
  - Profile field rheop:priceYear: 2025
  - Profile field rheop:estimationMethod: C004 multiplied by the inflation ratio X001

Links:

  - C005 *estimate derived from* ([RHEO:1000026](http://purl.obolibrary.org/obo/RHEO_1000026)) C004
  - C005 *estimate derived from* ([RHEO:1000026](http://purl.obolibrary.org/obo/RHEO_1000026)) X001

## 4. A parameter and its assignment

The parameter is the model's named input. The assignment says which estimate fills it, in which model version and analysis, and why.

- **PAR_c_admission**, unit cost of an emergency admission
  - Class: economic model parameter ([RHEO:0000029](http://purl.obolibrary.org/obo/RHEO_0000029))
- **A023** (no label in the example)
  - Class: parameter assignment ([RHEO:0000030](http://purl.obolibrary.org/obo/RHEO_0000030))
  - Profile field rheop:analysisLabel: base case
  - Profile field rheop:rationale: 2024 schedule inflated to 2025 prices; 2025 schedule not yet published.

Links:

  - A023 *for model version* ([RHEO:1000013](http://purl.obolibrary.org/obo/RHEO_1000013)) V003
  - A023 *assigns parameter* ([RHEO:1000012](http://purl.obolibrary.org/obo/RHEO_1000012)) PAR_c_admission
  - A023 *selects estimate* ([RHEO:1000010](http://purl.obolibrary.org/obo/RHEO_1000010)) C005

## 5. Kinds of occurrence and probabilities

Disease progression is a state change, not a clinical event in the 0.5.1 sense. In 0.5.1 the event type specification and the probability estimate name state changes beside clinical events and death, so these records keep their meaning.

- **ET_progression**, Progression of Merrow's disease (event type)
  - Class: clinical event type specification ([RHEO:0000005](http://purl.obolibrary.org/obo/RHEO_0000005))
- **PR002**, Annual probability of progression on standard care (PR002)
  - Class: probability estimate ([RHEO:0000016](http://purl.obolibrary.org/obo/RHEO_0000016))
  - Value in the example: 0.12 (probability per year)
  - Profile field rheop:sourceLocation: Table 5
  - Profile field rheop:estimationMethod: Converted from the 5-year progression rate in the cohort
- **HR001**, Hazard ratio for progression, zelvatrine versus standard care (HR001)
  - Class: relative effect estimate ([RHEO:0000018](http://purl.obolibrary.org/obo/RHEO_0000018))
  - Value in the example: 0.71 (hazard ratio)
  - Profile field rheop:sourceLocation: Figure 2
  - Profile field rheop:estimationMethod: Cox model, intention to treat, 5-year follow-up
- **PR005**, Annual probability of progression on zelvatrine (PR005)
  - Class: probability estimate ([RHEO:0000016](http://purl.obolibrary.org/obo/RHEO_0000016))
  - Value in the example: 0.0868 (probability per year)
  - Profile field rheop:estimationMethod: Rate r = -ln(1 - PR002); zelvatrine rate = r x HR001; probability = 1 - exp(-rate) over one year

Links:

  - PR002 *concerns event type* ([RHEO:1000003](http://purl.obolibrary.org/obo/RHEO_1000003)) ET_progression
  - PR005 *concerns event type* ([RHEO:1000003](http://purl.obolibrary.org/obo/RHEO_1000003)) ET_progression
  - PR005 *estimate derived from* ([RHEO:1000026](http://purl.obolibrary.org/obo/RHEO_1000026)) PR002
  - PR005 *estimate derived from* ([RHEO:1000026](http://purl.obolibrary.org/obo/RHEO_1000026)) HR001

## 6. The model run

A run executes one model version with a stated set of assignments. The run uses ten assignments; one is shown.

- **V003**, Zelvatrine model version 3.0
  - Class: economic model version ([RHEO:0000028](http://purl.obolibrary.org/obo/RHEO_0000028))
  - Profile field rheop:priceYear: 2025
- **RUN003**, Version 3.0 base case run
  - Class: model run ([RHEO:0000031](http://purl.obolibrary.org/obo/RHEO_0000031))
  - Profile field rheop:analysisLabel: base case

Links:

  - RUN003 *executes model version* ([RHEO:1000017](http://purl.obolibrary.org/obo/RHEO_1000017)) V003
  - RUN003 *uses assignment* ([RHEO:1000018](http://purl.obolibrary.org/obo/RHEO_1000018)) A023

## 7. Results

Each result is produced by the run. The incremental cost is computed from the two totals, and the ICER from the incremental cost and incremental QALYs.

- **R017**, Total cost per person, zelvatrine, version 3.0 base case (R017)
  - Class: model result ([RHEO:0000032](http://purl.obolibrary.org/obo/RHEO_0000032))
  - Value in the example: 131771 (GBP)
  - Profile field rheop:priceYear: 2025
- **R018**, Total cost per person, standard care, version 3.0 base case (R018)
  - Class: model result ([RHEO:0000032](http://purl.obolibrary.org/obo/RHEO_0000032))
  - Value in the example: 74011 (GBP)
  - Profile field rheop:priceYear: 2025
- **R010**, Incremental cost, version 3.0 base case (R010)
  - Class: model result ([RHEO:0000032](http://purl.obolibrary.org/obo/RHEO_0000032))
  - Value in the example: 57760 (GBP)
  - Profile field rheop:priceYear: 2025
- **R009**, Incremental QALYs, version 3.0 base case (R009)
  - Class: model result ([RHEO:0000032](http://purl.obolibrary.org/obo/RHEO_0000032))
  - Value in the example: 0.181 (QALYs)
- **R007**, ICER, zelvatrine versus standard care, version 3.0 base case (R007)
  - Class: model result ([RHEO:0000032](http://purl.obolibrary.org/obo/RHEO_0000032))
  - Value in the example: 319818 (GBP per QALY gained)
  - Profile field rheop:priceYear: 2025

Links:

  - R017 *produced by run* ([RHEO:1000019](http://purl.obolibrary.org/obo/RHEO_1000019)) RUN003
  - R010 *computed from result* ([RHEO:1000119](http://purl.obolibrary.org/obo/RHEO_1000119)) R017
  - R010 *computed from result* ([RHEO:1000119](http://purl.obolibrary.org/obo/RHEO_1000119)) R018
  - R007 *computed from result* ([RHEO:1000119](http://purl.obolibrary.org/obo/RHEO_1000119)) R010
  - R007 *computed from result* ([RHEO:1000119](http://purl.obolibrary.org/obo/RHEO_1000119)) R009

## What the chain shows

Values are rounded as stored in the example file, so a ratio worked from the rounded values can differ slightly.

Every number used by the model can be traced back to the estimate that supplied it and the document it came from. The estimate, the parameter and the assignment are separate records. A new estimate can replace an old one in a later model version without changing either the parameter or the earlier version.

Competency question 5 of the test harness uses the same records. It finds that version 3.0 still takes 2024 prices for some inputs while its price year is 2025.
