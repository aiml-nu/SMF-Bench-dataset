---
type: Model
title: thermally activated dislocation dynamics
description: Simulation coupling dislocation dynamics with kinetic Monte Carlo to model thermally activated glide and stress relaxation over long times.
tags: []
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation coupling dislocation dynamics with kinetic Monte Carlo to model thermally activated glide and stress relaxation over long times.

# Key facts

- Event rates follow an Arrhenius form k_i = k0 exp(-W/kT) for positive incremental work W, and k0 otherwise, with W the incremental work function.[^R0113]

# Equations

- $k_i=k_0\exp(-W[\tilde\xi_i^{n+1}|\xi^n]/kT)$ — Transition rate for event i; k0 pre-exponential factor, W incremental work, k Boltzmann constant, T temperature.[^R0113]
- $\Delta t=-\frac{1}{k_{total}}\ln(\rho_2)$ — Time increment of kinetic Monte Carlo step; rho_2 random number in (0,1).[^R0113]

# Related concepts

- [plastic strain recovery](/hardening_microstructure/plastic-strain-recovery.md)
- [dislocation pile-up](/hardening_microstructure/dislocation-pile-up.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 45, 46
