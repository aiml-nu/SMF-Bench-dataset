---
type: Model
title: flow stress model
description: Flow stress models (point list, Hollomon, Swift, point list plus Hollomon fit) used as FE input, where model choice affects forming simulation accuracy.
tags:
- flow stress
- fe input
- swift law
- hollomon law
- tensile data
- forming simulation
sources:
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flow stress models are mathematical or tabulated representations of material strength used as input to finite element forming simulations. Candidate representations include a point list of tensile data, the Hollomon law, the Swift law, and a point list combined with a Hollomon fit. The choice of representation changes the accuracy of simulated forming results.

# Key facts

### Model comparison
- Three flow stress input models were compared: the point list of tensile data up to ultimate tensile strength, the Swift fit, and the point list plus Hollomon fit [^R0326].
- The Swift model gave the highest accuracy among the three models for all steels tested [^R0326].

### Point list behaviour
- When a point list is input to the CAE code, the default flow stress beyond necking is held constant at the last value, which underpredicts thickness deviation at large strain [^R0326].

### Material-dependent results
- For 270 MPa mild steel, the Swift and point list plus Hollomon models were more accurate than the point list model in hemisphere forming thickness predictions [^R0326].
- For DP780 and DP980, the Swift and point list plus Hollomon models deviated more from experiment, possibly reducing springback prediction accuracy [^R0326].

# Practical guidance
- The Swift model was the most accurate of the three models tested across all steels in the source, so it is the preferred choice on that evidence [^R0326].
- Holding the point list flow stress constant beyond necking underpredicts thickness deviation at large strain, so the point list should not be relied on alone for large-strain forming [^R0326].
- For advanced high strength steels such as DP780 and DP980, the Swift and point list plus Hollomon models may reduce springback accuracy, so springback predictions should be checked against experiment [^R0326].

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [necking](/formability_failure/necking.md)
- [springback](/springback_residual/springback.md)
- [hemisphere forming](/process_design_simulation/hemisphere-forming.md)

[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 1, 2, 4, 5
