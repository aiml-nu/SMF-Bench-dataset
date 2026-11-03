---
type: Defect
title: tensile stress cracking
description: Cracking caused by build-up of tensile stress during forming, predicted by the Cockcroft-Latham damage criterion.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Cracking caused by build-up of tensile stress during forming, predicted by the Cockcroft-Latham damage criterion.

# Key facts

- Cockcroft-Latham criterion states fracture occurs when the deformation energy from the largest principal stress reaches a critical damage parameter C1.[^R0317]
- The normalized damage parameter divides the largest principal stress by the effective stress, allowing comparison of materials of different softness.[^R0317]
- In cylinder compression, the highest damage parameter and cracking site is at the middle of the bulge, driven by high circumferential tensile stress.[^R0317]

# Equations

- $\int_0^{\varepsilon_f} \sigma^{*}\, d\bar{\varepsilon} = C_1$ — Cockcroft-Latham damage criterion; sigma* largest principal stress, bar-epsilon effective strain, C1 critical damage parameter.[^R0317]

# Related concepts

- [necking](/formability_failure/necking.md)
- [formability](/formability_failure/formability.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 146, 148
