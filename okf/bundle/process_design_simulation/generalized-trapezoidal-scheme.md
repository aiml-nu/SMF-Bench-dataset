---
type: Operation
title: generalized trapezoidal scheme
description: Weighted time integration of stress blending explicit and implicit evaluations; the best accuracy for small increments is at weight 0.5.
tags: []
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Weighted time integration of stress blending explicit and implicit evaluations; the best accuracy for small increments is at weight 0.5.

# Key facts

- The generalized trapezoidal integration scheme weights explicit and implicit stress evaluations with parameter eta between 0 and 1, and best accuracy for small increments is obtained at eta equal to 0.5.[^R0552]
- Explicit material integration is easy to code but can lack stability, while implicit integration is preferred when numerical instability can occur.[^R0552]

# Equations

- $\sigma(t+\Delta t)=\sigma(t)+(1-\eta)S[\sigma(t),\dot\varepsilon(t),\bar\varepsilon(t)]\Delta t+\eta S[\sigma(t+\Delta t),\dot\varepsilon(t+\Delta t),\bar\varepsilon(t+\Delta t)]\Delta t$ — Generalized trapezoidal stress update; eta weight on the end-of-increment rate, S the stress rate function[^R0552]

# Related concepts

- [explicit formulation](/process_design_simulation/explicit-formulation.md)
- [implicit formulation](/process_design_simulation/implicit-formulation.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 25, 26
