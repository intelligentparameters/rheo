# RHEO 0.5.1 demonstration report

All example data is fictional.

## 1. Terms
- [PASS] 342 RHEO terms (core and both modules) have a label and a definition, and every live term a definition source (obsolete terms carry none since audit round 1)
- [PASS] All 208 classes, including the reused ones, have a definition, apart from 3 documented exemptions (imported classes whose own source gives none): exempt: COB_0000035 (completely executed planned process; COB 2025-12-15 gives it a label, parents and a disjointness axiom only; parent of RHEO_0000031 model run), NCBITaxon_9606 (Homo sapiens; NCBITaxon taxslim 2026-11-09 gives no taxon a textual definition; used in the agent ranges and record rules), OMRSE_00000095 (payer role; OMRSE 2026-09-03 gives it a label and a parent only; parent of RHEO_0000040 health care payer role, whose editor note says so)
- [PASS] No live RHEO data property or datatype is left (77 data properties and 5 datatypes, all obsolete), and each one made obsolete in 0.5.1 names its successor with oboInOwl:consider
- [PASS] No RHEO datatype keeps a datatype definition (the profile uses xsd:date, xsd:duration and xsd:gYear)

## 1b. Modules (the core does not depend on them)
- [PASS] The core (rheo-edit.owl) mentions none of the 15 module terms, and rheo.owl none of the 5 RNI terms
- [PASS] The core record rules mention no module term, apart from the two uncertainty relations that the distribution rule accepts in place of the parameter text (adapted after curator decision 4, F5): allowed in the distribution rule only: 1000111, 1000114
- [PASS] ODK layout since audit round 2 (F15): the edit file imports the uncertainty component and no RNI file, the RNI product imports the main release by its 2026-11-21 version IRI, and the uncertainty component imports no RHEO file
- [PASS] No literal in the ontology files uses xsd:date, which is outside the OWL 2 datatype map
- [PASS] The RNI module is labelled as the reading adopted for this version, kept apart from the core
- [PASS] rheo.owl alone (without the RNI product): reasoning over the examples finds no contradiction
- [PASS] rheo.owl alone (without the RNI product): the core record rules accept the worked example and every scenario

## 2. Meaning (OWL 2 RL reasoning)
- [PASS] Ontology with both modules, worked example, uncertainty example, 23 scenarios and edge cases: no contradictions
- [PASS] Planted contradiction detected: an assumption used as an estimate: Disjoint classes http://purl.obolibrary.org/obo/RHEO_0000011 and http://purl.obolibrary.org/obo/RHEO_0000020 have a common individual https://healthec...
- [PASS] Planted contradiction detected: two versions each the previous version of the other: Erroneous usage of asymmetric property http://purl.obolibrary.org/obo/RHEO_1000015 on https://healtheconomics.wiki/ontologies/rheo/example/V001 and ht...
- [PASS] Planted contradiction detected: one assignment with an estimate and an assumption as its two bases (at most one basis): Disjoint classes http://purl.obolibrary.org/obo/RHEO_0000011 and http://purl.obolibrary.org/obo/RHEO_0000020 have a common individual https://healthec...

## 3. Records (SHACL: core rules and module rules)
- [PASS] Worked example, uncertainty example and 23 scenarios pass every record rule
  - warning on S_CLAXTON2015: No publication date recorded.
  - warning on TR_K03_2: Replacement judged at the coarser of two levels of detail (through a refinement, renaming or merger): progression within the refined or merged state cannot be detected.
  - warning on U021: No uncertainty recorded: this estimate cannot be used in a probabilistic sensitivity analysis.
  - warning on PR_BG: No uncertainty recorded: this estimate cannot be used in a probabilistic sensitivity analysis.
  - warning on EST_KPROD: No uncertainty recorded: this estimate cannot be used in a probabilistic sensitivity analysis.
  - warning on REC2: The recommendation does not name the model results it relied on.
  - warning on C006: No uncertainty recorded: this estimate cannot be used in a probabilistic sensitivity analysis.
  - warning on R303: This result was produced with a confidential value and could reveal it, but is not marked confidential.
  - warning on R304: This result was produced with a confidential value and could reveal it, but is not marked confidential.
  - warning on X001: No uncertainty recorded: this estimate cannot be used in a probabilistic sensitivity analysis.
  - warning on EST_KPROD: No source location recorded: say where in the source the value was taken from (for example, Table 3).
- [PASS] 35 legitimate edge cases pass
- [PASS] BAD01 rejected: Missing context: this estimate must say which population it applies to.
- [PASS] BAD02 rejected: A utility cannot exceed 1 (full health). Negative values (worse than dead) are allowed.
- [PASS] BAD03 rejected: Missing context: a cost estimate needs its price year (2024) or financial year (2023/24).
- [PASS] BAD04 rejected: An assignment must select exactly one estimate or adopt exactly one assumption, not both and not neither.
- [PASS] BAD05 rejected: The value lies outside its own uncertainty interval.
- [PASS] BAD06 rejected: A model run used an assignment that belongs to a different model version.
- [PASS] BAD07 rejected: Missing context: a probability needs its time interval (for example, P1Y), or must be marked 'per event'.
- [PASS] BAD09 rejected: The population must be a population specification.
- [PASS] BAD10 rejected: A notice must name the document it corrects or retracts.
- [PASS] BAD11 rejected: A model result needs exactly one numeric value.
- [PASS] BAD12 rejected: The parameter is not one of the model version's parameters.
- [PASS] BAD13 rejected: The estimate's currency differs from the model version's currency; convert it as a derived estimate first.
- [PASS] BAD14 rejected: A model run must list the parameter assignments it used.
- [PASS] BAD15 rejected: The interval level is a proportion, such as 0.95.
- [PASS] BAD16 rejected: A standard error cannot be negative.
- [PASS] BAD17 rejected: Missing provenance: no chain of 'taken from source' or 'derived from' reaches a document or a dataset.
- [PASS] BAD18 rejected: A model version cannot be among its own previous versions.
- [PASS] BAD19 rejected: A result with a monetary unit needs its currency code and price year.
- [PASS] BAD20 rejected: The distribution family must be a STATO distribution: beta (STATO_0000177), Gamma (STATO_0000268), log normal (STATO_0000438) or normal (STATO_0000227).
- [PASS] BAD21 rejected: The run does not set every parameter of its model version.
- [PASS] BAD22 rejected: An estimate needs a numeric value, or a missingness reason (not reported, not applicable, not yet extracted), so that a missing value is never read as zero.
- [PASS] BAD30 rejected: The cost is not the quantity used multiplied by the unit cost.
- [PASS] BAD31 rejected: The kind of resource valued is not counted in this perspective.
- [PASS] BAD32 rejected: Stock and flows do not balance: this count is not the previous count plus inflows minus outflows over the period.
- [PASS] BAD33 rejected: The state is not part of the classification scheme version used.
- [PASS] BAD34 rejected: The two observations of a transition must record the same person or entity.
- [PASS] BAD35 rejected: The later observation must be dated after the earlier one.
- [PASS] BAD37 rejected: The asserted RNI type of this transition contradicts its observations and the recorded changes in possibilities.
- [PASS] BAD38 rejected: A price agreement records a net price (has price basis net); a list price is recorded as a list price, not as an agreement.
- [PASS] BAD39 rejected: A recommendation must state its decision: recommended, recommended with restrictions, recommended with managed access, recommended only in research, not recommended or terminated appraisal.
- [PASS] BAD40 rejected: The unit cost values a different kind of resource from the one recorded.
- [PASS] BAD41 rejected: The two observations use versions of different classification schemes, so they cannot form a transition.
- [PASS] BAD42 rejected: A transition cannot leave a state that the transition specification for this classification scheme version treats as absorbing (such as dead).
- [PASS] BAD43 rejected: The observations are not consecutive: another observation of the same entity in the same scheme lies between them.
- [PASS] BAD44 rejected: The same entity is recorded in two different states of the same scheme on the same date; the states of a scheme are mutually exclusive.
- [PASS] BAD46 rejected: This estimate is taken from a confidential source or price but is not marked confidential.
- [PASS] BAD47 rejected: A payment record must name who paid: an organization, a household or a person.
- [PASS] BAD48 rejected: A costing process produced a cost record under a different perspective from its own.
- [PASS] BAD49 rejected: Sensitivity and specificity are proportions between 0 and 1.
- [PASS] BAD50 rejected: A conversion must convert between two different currencies.
- [PASS] BAD51 rejected: Value does not conform to Shape rheop:StockOrGroup. See details for more information.
- [PASS] BAD52 rejected: Stock and flow measurements record observed counts; projections are projected counts produced by a model run.
- [PASS] BAD53 rejected: A payment record needs its date.
- [PASS] BAD55 rejected: The same entity is recorded on the same date in states of two versions of one classification that do not correspond (neither refines, renames or merges the other).
- [PASS] BAD55b rejected: The same entity is recorded on the same date in states of two versions of one classification that do not correspond (neither refines, renames or merges the other).
- [PASS] BAD56 rejected: The same entity is recorded on the same date in states of two versions of one classification that do not correspond (neither refines, renames or merges the other).
- [PASS] BAD56b rejected: The same entity is recorded on the same date in states of two versions of one classification that do not correspond (neither refines, renames or merges the other).
- [PASS] BAD57 rejected: 'Counts flow from' is for counts only: record where a patient movement starts with has start location (RO_0002231).
- [PASS] BAD60 rejected: An assignment must state the analysis it belongs to (for example, base case); a missing label is not read as the base case.
- [PASS] BAD61 rejected: Incomplete justification: a placeholder such as TBC, n/a or an empty text is not a reason.
- [PASS] BAD62 rejected: Incomplete justification: the assignment says its basis is unchanged, but the previous model version assigned this parameter a different estimate or assumption.
- [PASS] BAD63 rejected: Missing measurement context: the estimate or assumption this assignment uses has no unit or scale.
- [PASS] BAD64 rejected: Missing population context: the patient-level estimate or assumption this assignment uses does not say which population it applies to.
- [PASS] BAD65 rejected: Missing time interval: the probability this assignment uses has no time interval and is not marked per event.
- [PASS] BAD66 rejected: The run uses an assignment that is not labelled for the run's analysis: state the analysis on the assignment explicitly.
- [PASS] BAD67 rejected: A perspective given only as text is not accepted: link the perspective specification (under perspective), which is authoritative; the text is a label.
- [PASS] BAD68 rejected: The value set field names an instrument or its version (EQ-5D-3L, UK value set): record the instrument and its version separately.
- [PASS] BAD69 rejected: Not a valid date: 2025-02-30. A profile date field needs an xsd:date YYYY-MM-DD naming a day that exists; dcterms:issued may also be a typed year and month (xsd:gYearMonth, YYYY-MM) or year (xsd:gYear, YYYY).
- [PASS] BAD70 rejected: Observation after recording: the record was made before the date of what it records.
- [PASS] BAD71 rejected: An approved record needs its reviewer (reviewed by), its review date and its approval scope.
- [PASS] BAD72 rejected: A record status is one of: draft, reviewed, approved.
- [PASS] BAD73 rejected: 'Is absorbing' on a state description is obsolete: state it in a transition specification for the model version or classification scheme version concerned (treats as absorbing).
- [PASS] BAD74 rejected: A transition specification for a classification scheme version can only treat a state of that version as absorbing.
- [PASS] BAD75 rejected: An opportunity cost must name the forgone alternative, an intervention or a kind of care process; a monetary valuation alone does not establish it, and a kind of resource is not an alternative use.
- [PASS] BAD76 rejected: A total is not the sum of the cost records it adds.
- [PASS] BAD77 rejected: An adjusted cost record needs the factor it applies (uses adjustment factor), and its value must be the adjusted cost multiplied by that factor.
- [PASS] BAD78 rejected: An incremental cost record compares exactly two cost records, names the option and the comparator, and its value must be the option's cost minus the comparator's.
- [PASS] BAD79 rejected: A cost record must show how its value was produced: a resource use valued at a unit cost, a sum of cost records, an adjustment, a comparison of two alternatives, or an estimation method.
- [PASS] BAD80 rejected: A funding rule requires a class of directive record (such as marketing authorisation), named by its class IRI; https://healtheconomics.wiki/ontologies/rheo/example/MA1 is not such a class.
- [PASS] BAD81 rejected: An introduced state must belong to the resulting version, and must be new: not in the revised version, and not a refinement, renaming or merger of its states.
- [PASS] BAD82 rejected: A record of an opened state needs its effective date (YYYY-MM-DD).
- [PASS] BAD83 rejected: A knowledge change record concerns exactly one state observation.
- [PASS] BAD84 rejected: An innovation needs a record that the later state was opened between the two observations (records opened state); a new category in a classification, or a classification revision, is not enough.
- [PASS] BAD85 rejected: An actively reproduced replacement must be a replacement with linked state maintenance resource use (a process, intervention or resource use) dated between the two observations.
- [PASS] BAD86 rejected: A correlation coefficient lies between -1 and 1.
- [PASS] BAD87U rejected: The structured parameters do not match the distribution family: beta needs alpha and beta; Gamma needs shape and scale or rate; log normal needs meanlog and sdlog; normal needs mean and sd.
- [PASS] BAD88 rejected: A joint uncertainty specification covers at least two quantities, each given by its own uncertainty specification.
- [PASS] BAD89 rejected: This parameter must be greater than zero (alpha, beta, shape, scale, rate, sd and sdlog are positive).
- [PASS] BAD91 rejected: This estimate is derived from a confidential estimate but is not marked confidential.
- [PASS] BAD92 rejected: Incomplete justification: a placeholder such as TBC, n/a or an empty text is not a reason.
- [PASS] BAD93 rejected: An empty duration (P) is not a duration: give at least one number and unit, such as P1Y or PT12H.
- [PASS] BAD94 rejected: The run uses two assignments for the same parameter in its analysis: https://healtheconomics.wiki/ontologies/rheo/example/PAR_u_stable is set twice.
- [PASS] BAD95 rejected: An approved record needs its reviewer (reviewed by), its review date and its approval scope.
- [PASS] BAD96 rejected: An incremental cost record compares a cost record of a different currency, price year or perspective from its own (https://healtheconomics.wiki/ontologies/rheo/example/BAD96c).
- [PASS] BAD97 rejected: An opportunity cost must name the forgone alternative, an intervention or a kind of care process; a monetary valuation alone does not establish it, and a kind of resource is not an alternative use.
- [PASS] BAD98 rejected: An inflation or deflation keeps the currency of the cost it adjusts and changes its price year.
- [PASS] BAD99 rejected: A total adds discounted and undiscounted cost records together.
- [PASS] BAD100 rejected: The text copy of the distribution parameters disagrees with the structured parameters, which are authoritative (alpha).
- [PASS] BAD101 rejected: A quantity drawn in a draw set needs its distribution family.
- [PASS] BAD102 rejected: A correlation specification must belong to one joint uncertainty specification, which states how the correlated draws are produced.
- [PASS] BAD103 rejected: The correlations stated for three of these quantities cannot hold together: the correlation matrix is not positive semi-definite.
- [PASS] BAD104 rejected: This probabilistic run neither draws, nor derives from drawn quantities, the value assigned by https://healtheconomics.wiki/ontologies/rheo/example/A016, and gives no reason for holding it fixed.
- [PASS] BAD105 rejected: The unit code of the estimate or assumption differs from the unit code of the parameter.
- [PASS] BAD106 rejected: The cost is borne by https://healtheconomics.wiki/ontologies/rheo/example/HH1, whose costs this perspective does not count.
- [PASS] BAD107 rejected: The ICER is not the incremental cost divided by the incremental QALYs it is computed from.
- [PASS] BAD108 rejected: A record of an opened state must say where or for whom the state became open, a population (applies to population) or an area (records opened area). A public health programme may name its population through a record of the programme (records process, applies to population).
- [PASS] BAD109 rejected: A record has one reviewer, an organization or a person.
- [PASS] BAD110 rejected: Only an institutional act records an opened state, that is a public health programme, a marketing authorisation, a health technology assessment recommendation, a funding rule, a benefit package specification or a price agreement. Any other data item is not evidence that a state was opened.
- [PASS] WARN36 flagged as a warning, not rejected: The payment differs from the tariff it was made under: record the adjustment or cost-sharing that explains it.
- [PASS] WARN54 flagged as a warning, not rejected: The stock changed since the previous count but no flows are recorded for the period, so the balance cannot be checked.
- [PASS] WARN55 flagged as a warning, not rejected: A flow straddles a count date, so the balance for this period cannot be checked: record flows within the periods between counts.
- [PASS] WARN57 flagged as a warning, not rejected: This utility was measured in people but values a model state, and no person is ever in a model state: value the clinical or classification state description that the model state represents.
- [PASS] WARN58 flagged as a warning, not rejected: The two observations used different methods and no knowledge change record explains the difference: the change of state may come from the method.
- [PASS] No valid record is rejected when bad records are mixed in

## 4. RNI classification (RNI module: Replacement, Novation, Innovation)
- [PASS] Every one of 47 transitions gets exactly one result: replacement, novation, innovation or unclassified
  - replacement 29 (of which actively reproduced 1), novation 15, innovation 3, unclassified 0
- [PASS] Every innovation rests on a recorded change in possibilities, not on a new category alone: TR_C05_2, TR_TRT_K04_1, TR_C02_2
- [PASS] Reasoning over the classified transitions finds no contradiction
- [PASS] The record rules accept the classified transitions (the rule and the RNI module's record rules agree)
- [PASS] Edge cases: back over several versions and merged states (OK25 to OK27, OK29); a new category with no new possibility is left unclassified (OK30); a change in knowledge is left unclassified (OK31); a state already listed but opened between the observations is an innovation (OK32); a refinement of dead is not a move out of it (OK37); a local opening counts only in its area (OK38, OK39); maintenance whose period overlaps the interval counts (OK40): {'OK25': ['0000068'], 'OK26': ['0000068'], 'OK27': ['0000069'], 'OK29': ['0000068'], 'OK30': ['0000131'], 'OK31': ['0000131'], 'OK32': ['0000070'], 'OK37': ['0000068'], 'OK38': ['0000070'], 'OK39': ['0000131'], 'OK40': ['0000068', '0000133']}
- [PASS] Unclassified transitions carry the reason: {'OK30': 'classification only: the later state is new to the classification and no change in possibilities is recorded', 'OK31': 'knowledge change: the later observation records what was learnt, not a change in the entity', 'OK39': 'entered before the recorded opening: the state is listed, but the change in possibilities that opened it is dated after the later observation'}

## 4b. QALYs and discounting (recomputed independently in Python)
  - K01: undiscounted 1.5600 (recorded 1.56), discounted at 3.5% 1.5340 (recorded 1.534)
  - K03: undiscounted 1.1250 (recorded 1.125), discounted at 3.5% 1.1089 (recorded 1.1089)
  - K05: undiscounted 1.5200 (recorded 1.52), discounted at 3.5% 1.4960 (recorded 1.496)
- [PASS] Recorded QALYs, undiscounted and discounted, match an independent calculation from the utility records

## 4c. Uncertainty extension: structured parameters are authoritative, the text is a copy
- [PASS] 9 uncertainty specifications with structured parameters: each text copy agrees with them
- [PASS] The draw set of the version 2.0 probabilistic analysis identifies the quantities sampled together: UNC_C004, UNC_C007, UNC_C008, UNC_HR001, UNC_PR002, UNC_U017, UNC_U020

## 4d. The worked model's results are recomputed from its records (src/u017_model.py)
- [PASS] Model version V002 states its settings: time horizon P40Y, cycle length P1Y, cost discount rate 0.035, outcome discount rate 0.035, currency GBP, price year 2024, perspective PSP_NHS, structure and stopping rule given
- [PASS] Model version V003 states its settings: time horizon P40Y, cycle length P1Y, cost discount rate 0.035, outcome discount rate 0.035, currency GBP, price year 2025, perspective PSP_NHS, structure and stopping rule given
- [PASS] Every stored result of the worked model's runs is recomputed
- [PASS] R005 (incremental cost-effectiveness ratio): stored 282934, recomputed 282934.0
- [PASS] R006 (incremental QALYs): stored 0.204, recomputed 0.204
- [PASS] R007 (incremental cost-effectiveness ratio): stored 319818, recomputed 319818.0
- [PASS] R008 (incremental cost): stored 57764, recomputed 57764.0
- [PASS] R009 (incremental QALYs): stored 0.181, recomputed 0.181
- [PASS] R010 (incremental cost): stored 57760, recomputed 57760.0
- [PASS] R011 (probability cost-effective at the threshold): stored 0.000, recomputed 0.0
- [PASS] R012 (total cost): stored 131695, recomputed 131695.0
- [PASS] R013 (total cost): stored 73931, recomputed 73931.0
- [PASS] R014 (total QALYs): stored 11.949, recomputed 11.949
- [PASS] R015 (total QALYs): stored 11.745, recomputed 11.745
- [PASS] R016 (incremental net monetary benefit): stored -52660, recomputed -52660.0
- [PASS] R017 (total cost): stored 131771, recomputed 131771.0
- [PASS] R018 (total cost): stored 74011, recomputed 74011.0
- [PASS] R019 (total QALYs): stored 12.317, recomputed 12.317
- [PASS] R020 (total QALYs): stored 12.137, recomputed 12.137
- [PASS] R021 (incremental net monetary benefit): stored -53245, recomputed -53245.0

## 5. Competency questions
- [PASS] CQ1 (from the briefing): Which model versions use an estimate from a source that was later corrected or withdrawn?
- [PASS] CQ2: What evidence and which assumptions does a result depend on, through any derivation chain?
- [PASS] CQ3: Which utility estimates exist for a health state, for which population, by which method, from which source?
- [PASS] CQ4: Which parameter assignments rest on a modelling assumption rather than on an estimate?
- [PASS] CQ5: Which cost estimates are in a different price year from the model version that uses them, or used by a version with no price year?
- [PASS] CQ6: Which estimates are used by more than one model version?
- [PASS] CQ7: For each model version, which parameters changed their estimate or assumption since the previous version, were added or were removed, and why? (base-case assignments)
- [PASS] CQ8: Which estimates or assumptions used in the latest model version have no uncertainty recorded (so cannot enter a probabilistic analysis)?
- [PASS] CQ9: Which estimates used by a model version apply to, or were measured in, a different population from the decision population?
- [PASS] CQ10 (from the briefing): Which assignments, model runs and results depend on a given estimate, directly or through a derived estimate?
- [PASS] CQ11: What resources did a care episode use, and what did each cost from a stated perspective?
- [PASS] CQ12: What does the costing of the same episode come to under each perspective it was costed from (the societal perspective adds informal care and lost work)?
- [PASS] CQ13: For each payment made under a tariff, how does the amount compare with the cost of the resources used in the process it paid for (like for like)?
- [PASS] CQ14: How do the observed transitions divide into replacement, novation and innovation (the RNI profile), period by period?
- [PASS] CQ15: Does an estimate agree with the records it was calculated from (events of its kind among those at risk in its dataset)?
- [PASS] CQ16: Which individual persons' records does a model result ultimately rest on (the full thread from result to reality)?
- [PASS] CQ17: For each period, does the waiting list balance (start + referrals in - people leaving = end)?
- [PASS] CQ18: In a stated year, how many patient movements were there from each care setting to each other care setting?
- [PASS] CQ19: Which households spent more than 10% of their consumption on health out of pocket in the same period and currency, how many people live in them, and how much is that in international (PPP) dollars?
- [PASS] CQ20: How does first-year progression differ by the deprivation quintile of the area people live in (an equity question)?
- [PASS] CQ21: For each projected year of a budget impact run, how many patients are on treatment, how many patient-years are treated, what is the net budget impact, and does it equal patient-years times the net annual cost (drug minus displaced care)?
- [PASS] CQ22 (from the briefing, taken to the decision): Which recommendations rest on evidence whose source was corrected or withdrawn, before or after the decision?
- [PASS] CQ23: How did the test perform in practice against the later reference standard, and what did the test kits cost per case detected (a stated perspective)?
- [PASS] CQ24: Among the clients of a stop smoking service, how many quit at four weeks, what did the service cost from the public sector perspective, and what was the gross cost per quitter?
- [PASS] CQ25: For each undiscounted QALY record, how many QALYs do the person's utility measurements over the record's period give, and does it match?
- [PASS] CQ26: In the trial, how complete is the 12-month follow-up in each arm, and what is the complete-case mean utility?
- [PASS] CQ27: What did the programme cost the Ministry of Health per DALY averted, in US dollars at the market exchange rate (financial cost; comparison districts as the counterfactual, unadjusted)?
- [PASS] CQ28: Following the money, what share of the programme's spending was covered by donor grants earmarked for it?
- [PASS] CQ29: How did the ward's nursing workforce change, quarter by quarter (headcount at the start, joiners, leavers, at the end), and does it balance?
- [PASS] CQ30: Under the outcomes-based agreement, which responding patients have been paid for under the agreement and which have not?
- [PASS] CQ31: Who paid for social care, and how much?
- [PASS] CQ32: Which enrolled households paid out of pocket for care their insurance covers?
- [PASS] CQ33: Period by period, what share of the vaccine doses used up was wasted, and what did the wasted doses cost?
- [PASS] CQ34: What was the carbon footprint of a care episode, resource by resource (the same resource use valued in carbon)?
- [PASS] CQ35: How did the number of hospital trusts prescribing the new medicine grow, quarter by quarter?
- [PASS] CQ36: Under the funding rule, which new technologies were open to the commissioner on a given date (authorised, and the latest recommendation by that date positive)?
- [PASS] CQ37: How much staff time did a consultation use, by staff group, and what did it cost from a stated perspective?
- [PASS] CQ38: Is each option cost-effective at the decision threshold, judged by its quadrant and net monetary benefit (incremental cost and QALYs from the same run, same currency, unit and price year)?
- [PASS] CQ39: Under an international reference pricing rule, which country's GDP (PPP)-adjusted net price sets the benchmark for a medicine, and at what price?
- [PASS] CQ40: Two registry patients stayed in stable disease through 2024. Both transitions are replacements (state persistence); for which is the state maintenance resource use recorded, so that it is also an actively reproduced replacement? (RNI module)
- [PASS] CQ41: Beyond unit cost valuation, which kinds of costing process produced which cost records, with what value and for which alternative?

## 5b. The questions stay correct when further valid records are added
- [PASS] CQ13 with a top-up payment for the same spell
- [PASS] CQ19 with an income record for the same household and period
- [PASS] CQ25 with a second QALY record for one person
- [PASS] CQ27 with a second payment tranche
- [PASS] CQ28 with a second payment tranche
- [PASS] CQ29 with a quarter with leavers only
- [PASS] CQ30 with a tariff payment about a responder
- [PASS] CQ33 with a second month of doses
- [PASS] CQ36 with a later negative re-review
- [PASS] CQ37 with the same staff time costed from a second perspective
- [PASS] CQ38 with a dominated option with a negative ICER, and an ICER without its components

## 6. The briefing's question, answered
- Zelvatrine model version 1.0 uses PR005 (same investigation via HR001). Source: ZEL-2 trial report (fictional), correction dated 2026-04-10 (notice after release). Affects the value used: check.
- Zelvatrine model version 2.0 uses PR005 (same investigation via HR001). Source: ZEL-2 trial report (fictional), correction dated 2026-04-10 (notice after release). Affects the value used: check.
- Zelvatrine model version 2.0 uses U017 (direct). Source: ZEL-2 trial report (fictional), correction dated 2026-04-10 (notice after release). Affects the value used: yes. A corrected value is available: U018.
- Zelvatrine model version 2.0 uses U020 (direct). Source: Merrow utility study (fictional), retraction dated 2026-08-01 (notice after release). Affects the value used: whole document.
- Zelvatrine model version 3.0 uses PR005 (same investigation via HR001). Source: ZEL-2 trial report (fictional), correction dated 2026-04-10 (notice before release). Affects the value used: check.
- Zelvatrine model version 3.0 uses U017 (direct). Source: ZEL-2 trial report (fictional), correction dated 2026-04-10 (notice before release). Affects the value used: yes. A corrected value is available: U018.
- Decision REC1 (2026-03-15) rests on PR005, whose source had a correction on 2026-04-10.
- Decision REC1 (2026-03-15) rests on U017, whose source had a correction on 2026-04-10.
- Decision REC1 (2026-03-15) rests on U020, whose source had a retraction on 2026-08-01.

## 7. A result traced to its evidence
ICER, zelvatrine versus standard care, version 2.0 base case (R005) depends on:
- unit cost of an emergency admission: C004 (assignment A014), from National cost schedule 2024 (fictional)
- annual cost of care in progressed disease: C008 (assignment A020), from Merrow cohort study (fictional)
- annual cost of care in stable disease: C007 (assignment A019), from Merrow cohort study (fictional)
- annual drug cost of zelvatrine per treated patient: C006 (assignment A018), from National drug price list 2024 (fictional)
- duration of the zelvatrine treatment effect: AS001 (assignment A017), a modelling assumption, no source
- annual probability of death from other causes (background mortality): PR_BG (assignment A0M2), from National life tables 2021 to 2023 (fictional)
- annual probability of progression, standard care: PR002 (assignment A015), from Merrow cohort study (fictional)
- annual probability of progression, zelvatrine: PR005 (assignment A016), calculated from HR001, from ZEL-2 long-term follow-up report (fictional)
- annual probability of progression, zelvatrine: PR005 (assignment A016), calculated from PR002, from Merrow cohort study (fictional)
- utility of progressed disease: U020 (assignment A013), from Merrow utility study (fictional)
- utility of stable disease: U017 (assignment A012), from ZEL-2 trial report (fictional)

## 8. A result traced down to the people behind it
Expected years in stable disease, standard care (R201) rests on PR010, calculated from the registry transitions of 10 persons: K01, K02, K03, K04, K05, K06, K07, K08, K09, K10.

## 9. Operational hooks (ops/)
- [PASS] 'Requires': the general reading of the funding rule (ops/funding-rule.rq) gives the same answer as CQ36: ['I001'] and ['I001']
- [PASS] 'Requires': without its marketing authorisation, zelvatrine no longer satisfies the rule
- [PASS] 'Requires': before the positive recommendation (1 January 2026) no technology satisfies the rule: []
- [PASS] 'Requires': a negative recommendation of the same date as the positive one defeats it
- [PASS] 'Requires': a rule that requires nothing is satisfied by nothing
- [PASS] 'Requires' under OWL: reasoning infers no marketing authorisation and links no rule to any record (punning is not existence)
- [PASS] 'Is confidential': none of the 12 planted values derived from a confidential price (its uncertainty, a derived estimate, a cost record, a total, an adjustment, an incremental cost, a result without a currency, a correlation) appears in the public view
- [PASS] 'Is confidential': the planted public control value stays in the public view
- [PASS] 'Is confidential': the confidential net price PRA_net is withheld from the public view of the release data
- [PASS] 'Is confidential': the confidential unit cost C301 is withheld from the public view of the release data
- [PASS] 'Is confidential': C301's standard error is withheld from the public view of the release data
- [PASS] 'Is confidential': the budget impact result R303 computed with C301 is withheld from the public view of the release data
- [PASS] 'Is confidential': a payment under the confidential outcomes-based agreement is withheld from the public view of the release data
- [PASS] 'Is confidential': a non-confidential value (the S2 ambulance cost) stays in the public view
- [PASS] 'Record status': the approved estimate U017 names its reviewer, review date and approval scope (BAD71 and BAD72 show the rejections)

## 9b. Concepts and types (Darrin Baines's brief, 15 October 2026)
- [PASS] https://healtheconomics.wiki/concept/cost and the type Cost estimate (RHEO_0000013): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/cost and the type Unit cost estimate (RHEO_0000014): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/cost and the type Cost record (RHEO_0000172): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/cost and the type Costing process (RHEO_0000073): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/resource-use and the type Resource use process (RHEO_0000057): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/resource-use and the type Resource use record (RHEO_0000071): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] https://healtheconomics.wiki/concept/resource-use and the type Resource use estimate (RHEO_0000015): different URIs; definition, BFO path, mapping, example and page address verified
- [PASS] Example page types/resource-use-process.html: shows the class URI, the definition, the link to https://healtheconomics.wiki/concept/resource-use, the 'Type definition' category and a noindex robots tag
- [PASS] Example page types/cost-record.html: shows the class URI, the definition, the link to https://healtheconomics.wiki/concept/cost, the 'Type definition' category and a noindex robots tag
- [PASS] No robots.txt in the package (noindex is not implemented by blocking crawlers)
- [PASS] All 136 published RHEO types: none uses a concept URI; each has a definition, one parent, a BFO path and top category, real relationships, an example, a /types/ address, and either live, justified, non-exact links to HEO concept pages matching the mapping file or the note 'no HEO concept yet'
- [PASS] Every type record gives its class IRI as an OBO PURL: []
- [PASS] Every live RHEO class has a type record, and every record is a live RHEO class: []
- [PASS] No class in the ontology uses a HEO concept URI
- [PASS] Page addresses are unique
- [PASS] Changed labels keep their class IRIs and record the old label as an alternative label
  - 136 type records in types/rheo-types.json and types/rheo-types.csv; 136 link HEO concepts, 0 say 'no HEO concept yet'; concepts checked against the catalog export catalog-2026-12-10 (concepts.csv and dictionary.csv, status PUBLISHED)

## 10. Worked evaluation (worked_evaluation.py)
- [PASS] The clean records pass every check (record rules, module rules, OWL 2 RL, RNI rule): []
- [PASS] E01 Two bases on one assignment: caught by record rules: An assignment must select exactly one estimate or adopt exactly one assumption, not both and not neither.
- [PASS] E01 Two bases on one assignment: caught by OWL reasoning: Disjoint classes http://purl.obolibrary.org/obo/RHEO_0000011 and http://purl.obolibrary.org/obo/RHEO_0000020 have a common individual https:
- [PASS] E02 Model version of an assignment does not match the run: caught by record rules: A model run used an assignment that belongs to a different model version.
- [PASS] E03 Missing units: caught by record rules: Missing measurement context: an estimate needs its unit or scale.
- [PASS] E03 Missing units: caught by record rules: Missing measurement context: the estimate or assumption this assignment uses has no unit or scale.
- [PASS] E04 Unlabelled analysis: caught by record rules: An assignment must state the analysis it belongs to (for example, base case); a missing label is not read as the base case.
- [PASS] E04 Unlabelled analysis: caught by record rules: The run uses an assignment that is not labelled for the run's analysis: state the analysis on the assignment explicitly.
- [PASS] E05 Approved without a reviewer: caught by record rules: An approved record needs its reviewer (reviewed by), its review date and its approval scope.
- [PASS] E06 Observation after recording: caught by record rules: Observation after recording: the record was made before the date of what it records.
- [PASS] E07 Cross-version classification change claimed as innovation: caught by RNI module rules: An innovation needs a record that the later state was opened between the two observations (records opened state); a new category in a classi
- [PASS] E07 Cross-version classification change claimed as innovation: caught by RNI rule: TR_C02_2 -> 0000131 (classification only: the later state is new to the classification and no change in possibilities is recorded)
- [PASS] E08 Missing population context: caught by record rules: Missing context: this estimate must say which population it applies to.
- [PASS] E08 Missing population context: caught by record rules: Missing population context: the patient-level estimate or assumption this assignment uses does not say which population it applies to.
- [PASS] E09 Missing time interval: caught by record rules: Missing context: a probability needs its time interval (for example, P1Y), or must be marked 'per event'.
- [PASS] E09 Missing time interval: caught by record rules: Missing time interval: the probability this assignment uses has no time interval and is not marked per event.
- [PASS] E10 Incomplete justification (placeholder): caught by record rules: Incomplete justification: a placeholder such as TBC, n/a or an empty text is not a reason.
- [PASS] E11 Incomplete justification ('unchanged' when it changed): caught by record rules: Incomplete justification: the assignment says its basis is unchanged, but the previous model version assigned this parameter a different est
- [PASS] E12 Perspective given only as text: caught by record rules: A perspective given only as text is not accepted: link the perspective specification (under perspective), which is authoritative; the text i
- [PASS] E13 Instrument and value set run together: caught by record rules: The value set field names an instrument or its version (EQ-5D-3L, UK value set): record the instrument and its version separately.
- [PASS] E14 Absorption stated on a state description: caught by record rules: 'Is absorbing' on a state description is obsolete: state it in a transition specification for the model version or classification scheme ver
- [PASS] E15 A date that does not exist: caught by record rules: Not a valid date: 2026-02-30. A profile date field needs an xsd:date YYYY-MM-DD naming a day that exists; dcterms:issued may also be a typed
- [PASS] E16 Correlation outside its range: caught by uncertainty module rules: A correlation coefficient lies between -1 and 1.
- [PASS] E17 An assumption used as an estimate: caught by record rules: 'Selects estimate' must point to an estimate.
- [PASS] E17 An assumption used as an estimate: caught by OWL reasoning: Disjoint classes http://purl.obolibrary.org/obo/RHEO_0000011 and http://purl.obolibrary.org/obo/RHEO_0000020 have a common individual https:
- [PASS] E18 A transition out of an absorbing state: caught by record rules: A transition cannot leave a state that the transition specification for this classification scheme version treats as absorbing (such as dead
The trace and the full table are in worked-evaluation-report.md.

OVERALL: ALL CHECKS PASSED
