---
type: Model
title: linearised perturbation technique
description: Linear stability analysis that perturbs the local equilibrium equations to predict necking from the current stress and strain state.
tags: []
sources:
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Linear stability analysis that perturbs the local equilibrium equations to predict necking from the current stress and strain state.

# Key facts

- The method applies a first-order Taylor expansion to the local equilibrium equations with a perturbation of the form exp(eta t) exp(i xi x.n); a non-trivial solution requires the determinant of the linearised operator to vanish.[^R0342]
- Because it analyses the current state, the criterion can be implemented in a finite element code as post-processing of stress, strain and eta-roots at each step without complex new developments.[^R0342]
- The approach is adaptable to various yield criteria, damage models and 2D or 3D stress states, though the analytical expressions become complex.[^R0342]

# Equations

- $\det A(U_0,\varphi,\delta,\eta)=P_{\varphi,\delta,U_0}(\eta)=0$ — Characteristic polynomial in the temporal growth rate eta; A is the linearised non-linear equilibrium operator; phi is the band orientation angle.[^R0342]
- $\mathrm{Re}(\eta)>0$ — Instability (necking) condition on the growth rate eta; a positive threshold is used in practice.[^R0342]
- $l=\frac{h}{\sin\varphi}$ — Width of the necking band l from sheet thickness h and band orientation angle phi.[^R0342]

# Related concepts

- [necking](/formability_failure/necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [yield locus](/plasticity/yield-locus.md)
- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 1, 3, 4, 7, 8, 13, 14
