---
type: Model
title: j2 plasticity model for martensite
description: Isotropic J2 flow-rule model with power-law rate sensitivity used for the martensite phase in the dual-phase steel model, with an isotropic shear resistance that evolves by a saturating hardening law.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Isotropic J2 flow-rule model with power-law rate sensitivity used for the martensite phase in the dual-phase steel model, with an isotropic shear resistance that evolves by a saturating hardening law.

# Key facts

- Martensite is treated as an isotropic J2 material: the plastic strain rate follows a power law of the ratio of equivalent stress to flow resistance with reference rate and rate exponent parameters.[^R0003]
- The flow resistance hardens according to a power law in (1 - sigc/ss), where h0, ss and a are hardening parameters, so hardening saturates as the resistance approaches the saturation stress ss.[^R0003]

# Equations

- $\dot{\varepsilon}_p=\dot{\varepsilon}_0\left(\frac{\sigma}{\sigma_c}\right)^{1/m}$ — Equivalent plastic strain rate; sigma equivalent stress, sigma_c flow resistance, m rate-sensitivity exponent, epsilon0 reference strain rate.[^R0003]
- $d\sigma_c=h_0\left(1-\frac{\sigma_c}{\sigma_s}\right)^{a}\dot{\varepsilon}_p\,dt$ — Hardening increment of flow resistance; h0 initial hardening modulus, sigma_s saturation stress, a exponent.[^R0003]

# Related concepts

- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 181, 187
