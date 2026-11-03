---
type: Property
title: hardening curve
description: Flow stress as a function of plastic strain; accuracy beyond uniform elongation controls necking and FLD predictions in FE simulation.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow stress as a function of plastic strain; accuracy beyond uniform elongation controls necking and FLD predictions in FE simulation.

# Key facts

- Overestimating the hardening around uniform elongation in FE input leads to a wrong prediction of formability; the bulge-derived hardening correction for a 5xxx aluminium door panel changed the predicted FLD so that the observed fracture was predicted.[^R0055]
- Hardening curves based on extrapolated tensile data can be over- or underestimated depending on how well the chosen empirical function fits the material.[^R0055]

# Equations

- $\bar\varepsilon^{pl}_{UE}\cdot\text{hardening coefficient}\ \text{(Considère)}: n \geq \varepsilon^{pl}_{UE}$ — Considère criterion for diffuse necking: the hardening exponent at uniform elongation should not be smaller than the true plastic strain there[^R0055]

# Related concepts

- [hydraulic bulge test](/testing_characterisation/hydraulic-bulge-test.md)
- [necking](/formability_failure/necking.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 69, 73, 79, 80
