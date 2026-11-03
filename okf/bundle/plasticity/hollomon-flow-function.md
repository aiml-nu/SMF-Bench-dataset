---
type: Model
title: hollomon flow function
description: Power-law flow stress model sigma = C * epsilon^n; the study lets C and n depend on pre-strain to describe strain path changes.
tags: []
sources:
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law flow stress model sigma = C * epsilon^n; the study lets C and n depend on pre-strain to describe strain path changes.

# Key facts

- The Hollomon flow function with two parameters (characteristic stress C and strain hardening exponent n) fitted the standard flow curves of all three materials with correlation coefficients R of at least 0.9895.[^R0275]
- After tension pre-straining, the compression branch could be described by making C and n functions of pre-strain, which allowed the flow changes to be recorded.[^R0275]
- In torsion after tension, the changes appear mainly as a decrease in n while C stays approximately constant relative to simple torsion.[^R0275]
- For CuZn37 brass in tension after torsion, C decreases with increasing pre-strain while n shows no clear dependency; the function could not describe the C22 and Armco steel results.[^R0275]

# Equations

- $\sigma_f = C \,\varphi^{n}$ — Flow stress sigma_f equals characteristic stress C times accumulated equivalent strain phi raised to strain hardening exponent n; C and n are functions of pre-strain phi_0.[^R0275]

# Related concepts

- [flow curve](/hardening_microstructure/flow-curve.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)

[^R0275]: Strain path dependence of flow curves (1991), p. 3, 4
