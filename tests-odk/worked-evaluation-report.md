# RHEO 0.5.1 worked evaluation

All data fictional. Written by `worked_evaluation.py`; checks run on the u017 example, the uncertainty example and scenarios S1, S6 and S8.

## Part 1. One result traced back to its evidence

**ICER, zelvatrine versus standard care, version 2.0 base case (R005)**: 282934 GBP per QALY gained (GBP, 2024 prices).

- Produced by run **RUN002** (Version 2.0 base case run), analysis "base case", which executes **V002** (Zelvatrine model version 2.0, released 2026-01-20).
- The run uses 10 parameter assignments, each stating its analysis, model version, basis and reason:

| Assignment | Parameter | Analyses | Basis | Kind | Unit | Population | Interval | Reason |
|---|---|---|---|---|---|---|---|---|
| A012 | utility of stable disease | base case, probabilistic sensitivity analysis | U017 | estimate | utility (0 = dead, 1 = full health) | P003 |  | Trial population matches the decision population (moderate disease). |
| A013 | utility of progressed disease | base case, probabilistic sensitivity analysis | U020 | estimate | utility (0 = dead, 1 = full health) | P003 |  | First published estimate for progressed disease; replaces assumption AS002. |
| A014 | unit cost of an emergency admission | base case, probabilistic sensitivity analysis | C004 | estimate | GBP per admission |  |  | Latest national schedule. |
| A015 | annual probability of progression, standard care | base case, probabilistic sensitivity analysis | PR002 | estimate | probability per year | P001 | P1Y | Unchanged. |
| A016 | annual probability of progression, zelvatrine | base case, probabilistic sensitivity analysis | PR005 | estimate | probability per year | P003 | P1Y | Unchanged. |
| A017 | duration of the zelvatrine treatment effect | base case, probabilistic sensitivity analysis | AS001 | assumption | years |  |  | New parameter in version 2.0. |
| A018 | annual drug cost of zelvatrine per treated patient | base case, probabilistic sensitivity analysis | C006 | estimate | GBP per patient-year |  |  | List price; the managed access discount is not yet agreed. |
| A019 | annual cost of care in stable disease | base case, probabilistic sensitivity analysis | C007 | estimate | GBP per patient-year |  |  | State cost from the cohort, which matches the decision population's care pathway. |
| A020 | annual cost of care in progressed disease | base case, probabilistic sensitivity analysis | C008 | estimate | GBP per patient-year |  |  | State cost from the cohort, which matches the decision population's care pathway. |
| A0M2 | annual probability of death from other causes (background mortality) | base case, probabilistic sensitivity analysis | PR_BG | estimate | probability per year | P_GEN6064 | P1Y | National life tables for the age of the decision population; new parameter in version 2.0. |

Behind each basis (derivation, source, notices, uncertainty and review):

- **U017** (Utility of stable disease, ZEL-2 trial (U017)), value 0.78: from **ZEL-2 trial report (fictional)**, Table 3; source corrected by N001 on 2026-04-10; uncertainty: SE 0.02; distribution STATO_0000177 alpha = 333.8, beta = 94.2; drawn in DRAWS_V002; status approved by Fictional reviewer R1 (health economist) on 2026-01-12 for "Base case input of model version 2.0 for the fictional zelvatrine appraisal"
- **U020** (Utility of progressed disease, utility study (U020)), value 0.52: from **Merrow utility study (fictional)**, Table 4; source RETRACTED by N002 on 2026-08-01; uncertainty: SE 0.04; distribution STATO_0000177 alpha = 80.6, beta = 74.4; drawn in DRAWS_V002
- **C004** (Unit cost of an emergency admission, 2024 prices (C004)), value 3410.0: from **National cost schedule 2024 (fictional)**, Schedule line NEL-14; uncertainty: SE 210.0; distribution STATO_0000268 scale = 12.93, shape = 263.7; drawn in DRAWS_V002
- **PR002** (Annual probability of progression on standard care (PR002)), value 0.12: from **Merrow cohort study (fictional)**, Table 5; uncertainty: distribution STATO_0000177 alpha = 48.0, beta = 352.0; drawn in DRAWS_V002
- **PR005** (Annual probability of progression on zelvatrine (PR005)), value 0.0868: uncertainty: distribution STATO_0000177 alpha = 30.5, beta = 320.8
  - **HR001** (Hazard ratio for progression, zelvatrine versus standard care (HR001)), value 0.71: from **ZEL-2 long-term follow-up report (fictional)**, Figure 2; another report of the same trial (ZEL-2 trial report (fictional)) corrected on 2026-04-10; uncertainty: distribution STATO_0000438 meanlog = -0.3425, sdlog = 0.1034; drawn in DRAWS_V002
  - **PR002** (Annual probability of progression on standard care (PR002)), value 0.12: from **Merrow cohort study (fictional)**, Table 5; uncertainty: distribution STATO_0000177 alpha = 48.0, beta = 352.0; drawn in DRAWS_V002
- **AS001** (Treatment effect of zelvatrine lasts 5 years), value 5: assumption, justified: "Trial follow-up ends at 5 years; no effect is assumed beyond it. Tested in scenarios."; no uncertainty recorded
- **C006** (Annual cost of zelvatrine per treated patient at list price, 2024 (C006)), value 15600.0: from **National drug price list 2024 (fictional)**, Entry Z-1; no uncertainty recorded
- **C007** (Annual cost of care in stable disease, 2024 prices (C007)), value 1240.0: from **Merrow cohort study (fictional)**, Table 6; uncertainty: SE 120.0; distribution STATO_0000268 scale = 11.613, shape = 106.78; drawn in DRAWS_V002
- **C008** (Annual cost of care in progressed disease, 2024 prices (C008)), value 4860.0: from **Merrow cohort study (fictional)**, Table 6; uncertainty: SE 410.0; distribution STATO_0000268 scale = 34.588, shape = 140.51; drawn in DRAWS_V002
- **PR_BG** (Annual probability of death from other causes, age 60 to 64 (PR_BG)), value 0.0089: from **National life tables 2021 to 2023 (fictional)**, Table 2, ages 60 to 64, both sexes; no uncertainty recorded

- The recommendation that relied on R005: REC1 (recommended with managed access, 2026-03-15)

## Part 2. Errors planted one at a time, and the checks that catch them

Clean records first: 0 violations, contradictions or unclassified transitions (the record rules, the module rules, OWL 2 RL reasoning and the RNI rule all accept them).

| # | Error planted | What was changed | Expected check | Caught | Message |
|---|---|---|---|---|---|
| E01 | Two bases on one assignment | A012 also adopts assumption AS002 besides selecting U017. | record rules | yes | An assignment must select exactly one estimate or adopt exactly one assumption, not both and not neither. |
| E01 | Two bases on one assignment | A012 also adopts assumption AS002 besides selecting U017. | OWL reasoning | yes | Disjoint classes https://healtheconomics.wiki/ontologies/rheo/RHEO_0000011 and https://healtheconomics.wiki/ontologies/rheo/RHEO_0000020 have a common individual https://healtheconomics.wiki/ontologie |
| E02 | Model version of an assignment does not match the run | Run RUN002 (version 2.0) also uses A021, which belongs to version 3.0. | record rules | yes | A model run used an assignment that belongs to a different model version. |
| E03 | Missing units | The unit of U017 is deleted. | record rules | yes | Missing measurement context: an estimate needs its unit or scale. |
| E03 | Missing units | The unit of U017 is deleted. | record rules | yes | Missing measurement context: the estimate or assumption this assignment uses has no unit or scale. |
| E04 | Unlabelled analysis | The analysis label of A014 is deleted (it is not read as the base case). | record rules | yes | An assignment must state the analysis it belongs to (for example, base case); a missing label is not read as the base case. |
| E04 | Unlabelled analysis | The analysis label of A014 is deleted (it is not read as the base case). | record rules | yes | The run uses an assignment that is not labelled for the run's analysis: state the analysis on the assignment explicitly. |
| E05 | Approved without a reviewer | U017 stays 'approved' but its reviewer is deleted. | record rules | yes | An approved record needs its reviewer (reviewed by), its review date and its approval scope. |
| E06 | Observation after recording | K03's 2025 observation is recorded on 10 January, before the 15 January visit it records. | record rules | yes | Observation after recording: the record was made before the date of what it records. |
| E07 | Cross-version classification change claimed as innovation | The statement that the vaccine programme opened 'vaccinated' is deleted, and C02's move into 'vaccinated' (a state added by version 2 of the classification) is asserted as an innovation. | RNI module rules | yes | An innovation needs a record that the later state was opened between the two observations (records opened state); a new category in a classification, or a classification revision, is not enough. |
| E07 | Cross-version classification change claimed as innovation | The statement that the vaccine programme opened 'vaccinated' is deleted, and C02's move into 'vaccinated' (a state added by version 2 of the classification) is asserted as an innovation. | RNI rule | yes | TR_C02_2 -> 0000131 (classification only: the later state is new to the classification and no change in possibilities is recorded) |
| E08 | Missing population context | The population that PR002 applies to is deleted. | record rules | yes | Missing context: this estimate must say which population it applies to. |
| E08 | Missing population context | The population that PR002 applies to is deleted. | record rules | yes | Missing population context: the patient-level estimate or assumption this assignment uses does not say which population it applies to. |
| E09 | Missing time interval | The time interval of PR002 is deleted. | record rules | yes | Missing context: a probability needs its time interval (for example, P1Y), or must be marked 'per event'. |
| E09 | Missing time interval | The time interval of PR002 is deleted. | record rules | yes | Missing time interval: the probability this assignment uses has no time interval and is not marked per event. |
| E10 | Incomplete justification (placeholder) | The reason given by A013 is replaced by 'TBC'. | record rules | yes | Incomplete justification: a placeholder such as TBC, n/a or an empty text is not a reason. |
| E11 | Incomplete justification ('unchanged' when it changed) | A022 (version 3.0) says 'Unchanged.' although version 2.0 used U020 and version 3.0 uses U021. | record rules | yes | Incomplete justification: the assignment says its basis is unchanged, but the previous model version assigned this parameter a different estimate or assumption. |
| E12 | Perspective given only as text | The perspective specification of C004 is deleted; its text label remains. | record rules | yes | A perspective given only as text is not accepted: link the perspective specification (under perspective), which is authoritative; the text is a label. |
| E13 | Instrument and value set run together | U017's instrument, version and value set are replaced by one text, 'EQ-5D-3L, UK value set'. | record rules | yes | The value set field names an instrument or its version (EQ-5D-3L, UK value set): record the instrument and its version separately. |
| E14 | Absorption stated on a state description | 'Dead' is marked 'is absorbing' on its state description, as in 0.2.2. | record rules | yes | 'Is absorbing' on a state description is obsolete: state it in a transition specification for the model version or classification scheme version concerned (treats as absorbing). |
| E15 | A date that does not exist | The release date of version 2.0 becomes 30 February 2026. | record rules | yes | Not a valid date: 2026-02-30. A profile date field needs an xsd:date YYYY-MM-DD naming a day that exists; dcterms:issued may also be a typed year and month (xsd:gYearMonth, YYYY-MM) or year (xsd:gYear |
| E16 | Correlation outside its range | The imposed correlation between the two utilities becomes 1.4. | uncertainty module rules | yes | A correlation coefficient lies between -1 and 1. |
| E17 | An assumption used as an estimate | A017 'selects' assumption AS001 as if it were an estimate, instead of adopting it. | record rules | yes | 'Selects estimate' must point to an estimate. |
| E17 | An assumption used as an estimate | A017 'selects' assumption AS001 as if it were an estimate, instead of adopting it. | OWL reasoning | yes | Disjoint classes https://healtheconomics.wiki/ontologies/rheo/RHEO_0000011 and https://healtheconomics.wiki/ontologies/rheo/RHEO_0000020 have a common individual https://healtheconomics.wiki/ontologie |
| E18 | A transition out of an absorbing state | K07, recorded dead in January 2026, is recorded in stable disease in June 2026. | record rules | yes | A transition cannot leave a state that the transition specification for this classification scheme version treats as absorbing (such as dead). |

Other findings reported for the same planted errors (secondary effects of the same change):

- E01: Incomplete justification: the assignment says its basis is unchanged, but the previous model version assigned this param / This probabilistic run neither draws, nor derives from drawn quantities, the value assigned by https://healtheconomics.w
- E02: The run uses two assignments for the same parameter in its analysis: https://healtheconomics.wiki/ontologies/rheo/exampl
- E07: TR_C05_2 -> 0000131 (classification only: the later state is new to the classification and no change in possibilities is / The asserted RNI type of this transition contradicts its observations and the recorded changes in possibilities.
- E13: An indirect utility needs its instrument (such as EQ-5D), the instrument version (such as 3L) and the value set (such as

What the reasoner can and cannot do here: OWL 2 RL finds E01 and E17 because estimates and assumptions are disjoint and an assignment has at most one basis. Under open-world semantics a missing unit, analysis or reviewer is not a contradiction, and two estimates as two bases would be read as the same thing, so those errors are caught by the record rules, not by reasoning.

OVERALL: EVERY PLANTED ERROR CAUGHT (303 s)
