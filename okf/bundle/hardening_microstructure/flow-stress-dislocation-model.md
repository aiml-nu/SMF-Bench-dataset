---
type: Model
title: flow stress dislocation model
description: Model giving flow stress from forest dislocation density, Taylor factor and strain rate, extended for solute-loaded dislocations after aging.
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

Model giving flow stress from forest dislocation density, Taylor factor and strain rate, extended for solute-loaded dislocations after aging.

# Key facts

- A single Taylor factor M = 3 and Saada constant alpha = 0.35 were used for all test directions, with no intrinsic texture anisotropy included.[^R0284]
- Solute-loaded forest dislocations are assumed to recover more slowly than unloaded ones, producing a higher initial work hardening rate after aging.[^R0284]

# Equations

- $\sigma = \sigma_0 + M\alpha\mu b\sqrt{\rho_f}\left(\frac{\dot\epsilon}{\dot\epsilon_0}\right)^m$ — Flow stress; sigma0 friction/yield stress, M Taylor factor, alpha Saada constant, mu shear modulus (80 GPa), b Burgers vector (0.205 nm), rho_f forest dislocation density, strain rate sensitivity m = 0.02.[^R0284]
- $\frac{d\rho_f}{d\epsilon} = k_3\sqrt{\rho_f^*} + k_1\sqrt{\rho_f} - k_2\rho_f$ — Forest dislocation storage including a term from solute-loaded dislocations with density rho_f*; k3 pre-factor for loaded dislocations.[^R0284]

# Related concepts

- [forest dislocation density](/hardening_microstructure/forest-dislocation-density.md)
- [mobile dislocation density](/hardening_microstructure/mobile-dislocation-density.md)
- [taylor factor](/plasticity/taylor-factor.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 14, 15, 18, 23
