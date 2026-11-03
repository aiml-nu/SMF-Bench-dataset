---
type: Property
title: type III residual stress
description: Intragranular back stress that produces kinematic hardening, modelled with an Armstrong-Frederick evolution law on each slip system.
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

Intragranular back stress that produces kinematic hardening, modelled with an Armstrong-Frederick evolution law on each slip system.

# Key facts

- Type III (intragranular) residual stress was added because the CPFE model alone captures only type II (intergranular) stress.[^R0013]
- A total back stress of 118 MPa from Cottrell's method on a strain-controlled test at plus or minus 0.6 percent strain gave an upper bound on the saturated intragranular residual stress.[^R0013]
- The Armstrong-Frederick evolution uses only two calibrating parameters, h and hD, and depends only on slip on the same system.[^R0013]

# Equations

- $\dot{X}_\alpha=h\dot{\gamma}_\alpha-h_D X_\alpha|\dot{\gamma}_\alpha|$ — Back stress evolution: h direct hardening coefficient, hD dynamic recovery coefficient; the ratio h/hD sets the saturation level of X.[^R0013]

# Related concepts

- [slip hardening](/hardening_microstructure/slip-hardening.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 9, 10, 16
