---
type: Model
title: louat-cottrell-bilby model
description: Phenomenological kinetic model for the growth of upper yield stress increase with aging time in ULC steel.
tags: []
sources:
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological kinetic model for the growth of upper yield stress increase with aging time in ULC steel.

# Key facts

- A good fit to the upper yield stress increase in this ULC steel used a maximum increase of 55 MPa and a characteristic time t* = 2.34e-16/D, with carbon diffusivity D0 = 1.2e-4 m2/min and activation energy Q = 85 kJ/mol.[^R0284]
- Additional hardening from carbide precipitation at higher temperatures or longer aging times was not needed to describe the data in the study.[^R0284]

# Equations

- $\frac{\Delta\sigma_u}{\Delta\sigma_{max}} = 1 - \exp\left[-\left(\frac{t}{t^*}\right)^{2/3}\right]$ — Fraction of maximum upper yield stress increase reached after aging time t; t* is a characteristic time, Δσ_max the maximum increase.[^R0284]
- $D = D_0 \exp\left(-\frac{Q}{RT}\right)$ — Diffusivity of carbon in alpha-iron; D0 pre-exponential factor, Q activation energy, R gas constant, T absolute temperature.[^R0284]

# Related concepts

- [strain aging](/hardening_microstructure/strain-aging.md)
- [bake hardening](/hardening_microstructure/bake-hardening.md)

[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 7
