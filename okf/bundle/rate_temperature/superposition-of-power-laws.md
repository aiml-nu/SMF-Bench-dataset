---
type: Model
title: superposition of power laws
description: Slip rate is split into a rate-insensitive glide term and a rate-sensitive climb term so that one constitutive model covers both plasticity and creep.
tags: []
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Slip rate is split into a rate-insensitive glide term and a rate-sensitive climb term so that one constitutive model covers both plasticity and creep.

# Key facts

- Dislocation climb is treated as the rate-controlling step in creep because the time spent gliding between obstacles is much shorter than the time spent climbing.[^R0013]
- The glide power law uses a large strain rate sensitivity exponent (n1 = 500) so that glide has little influence during dwells, while a small exponent (n2 = 10) with a much smaller reference strain rate (3e-8 1/s) governs creep.[^R0013]
- Separating plasticity and creep slip terms allowed accurate transition from plastic loading to creep dwells in multiple-dwell simulations, which retained prior deformation history.[^R0013]

# Equations

- $\dot{\gamma}_\alpha=\left[\dot{\gamma}_{0,1}\left(\frac{|\tau_\alpha-X_\alpha|}{g_\alpha}\right)^{n_1}+\dot{\gamma}_{0,2}\left(\frac{|\tau_\alpha-X_\alpha|}{g_\alpha}\right)^{n_2}\right]\mathrm{sgn}(\tau_\alpha-X_\alpha)$ — Slip rate on system alpha as sum of glide (subscript 1) and climb (subscript 2) power laws; gamma_dot_0 are reference strain rates, n are rate sensitivities, tau resolved shear stress, X back stress, g slip resistance.[^R0013]

# Related concepts

- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [creep](/rate_temperature/creep.md)
- [slip hardening](/hardening_microstructure/slip-hardening.md)
- [recovery](/hardening_microstructure/recovery.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 10, 17, 23, 26
