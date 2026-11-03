---
type: Equation
title: critical strain for necking in clad sheet
description: Model predicting the critical strain for necking and fracture of the hard core in a soft-clad sandwich sheet from layer thickness ratio and hardening exponents.
tags: []
sources:
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Model predicting the critical strain for necking and fracture of the hard core in a soft-clad sandwich sheet from layer thickness ratio and hardening exponents.

# Key facts

- The critical strain for necking increases with the thickness ratio of the hard layer and with the work hardening exponent of the hard core, and decreases with the work hardening exponent of the soft skin.[^R0517]
- Lower hardening in the skin transfers more stress to the core, so instability occurs sooner.[^R0517]
- The critical strain for fracture is larger than that for necking but follows the same trend.[^R0517]

# Equations

- $\varepsilon_c = \frac{n_h}{\sqrt{3}(1-H)}\left(1-\frac{k_s}{k_h}\varepsilon_s^{n_s-n_h}\right)$ — Critical equivalent strain for diffuse necking; H is initial thickness ratio of hard layer, n and k are hardening exponent and strength coefficient, subscripts s and h denote soft and hard layers.[^R0517]
- $r_c = 1-\exp\left(-\frac{\sqrt{3}}{2}\varepsilon_c\right)$ — Critical thickness reduction for diffuse necking corresponding to critical strain epsilon_c.[^R0517]
- $\varepsilon^*_{neck}=\frac{n_c}{\sqrt{3}(1-H)}\left(1-\frac{A_s}{A_c}\varepsilon^{*(n_s-n_c)}_{neck}\right)$ — Critical strain for necking of the hard layer; A_c and A_s are strength coefficients of hard and soft layers, n_c and n_s their hardening exponents.[^R0517]

# Related concepts

- [plastic instability in multilayer sheets](/formability_failure/plastic-instability-in-multilayer-sheets.md)
- [work-hardening exponent](/hardening_microstructure/work-hardening-exponent.md)
- [clad rolling](/formability_failure/clad-rolling.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 18, 19
