---
type: Operation
title: inverse method
description: Procedure for extracting a material flow curve by iteratively adjusting the input stress-strain curve in finite element simulations until the simulated tensile response matches the measured one.
tags: []
sources:
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Procedure for extracting a material flow curve by iteratively adjusting the input stress-strain curve in finite element simulations until the simulated tensile response matches the measured one.

# Key facts

- Early inverse methods traced the measured force-elongation curve by iterative FE simulations; the post-necking part was the main difficulty because strain increments there were not predefined.[^R0072]
- Joun et al. (2008) updated stress at each predefined elongation step with a ratio-based factor equal to measured force divided by simulated force, which requires restart options in general-purpose solvers and is computationally demanding.[^R0072]
- Most DIC-based inverse studies assume a constitutive model; using only displacement field data gives no way to verify the extracted curve.[^R0072]

# Equations

- $\bar{\sigma}_{j+1}(\bar{\varepsilon})=\bar{\sigma}_j(\bar{\varepsilon})\cdot\frac{F_{exp}}{F_{sim}}$ — Ratio-based stress update; F_exp measured force, F_sim simulated force at the same elongation step, j iteration index[^R0072]

# Related concepts

- [equivalent-plastic stress strain curve](/hardening_microstructure/equivalent-plastic-stress-strain-curve.md)
- [necking](/formability_failure/necking.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [constitutive model](/plasticity/constitutive-model.md)

[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 2, 3, 4, 6, 7, 10, 11
