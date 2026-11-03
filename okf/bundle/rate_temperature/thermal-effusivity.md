---
type: Property
title: thermal effusivity
description: Material property b = sqrt(rho c k) that governs how heat is shared at a tool-workpiece contact.
tags: []
sources:
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Material property b = sqrt(rho c k) that governs how heat is shared at a tool-workpiece contact.

# Key facts

- Frictional heat generated at a tool-part interface is shared between tool and part in proportion to their effusivities, the part taking the fraction b/(b+b_tool).[^R0581]

# Equations

- $b = \sqrt{\rho c k}$ — Thermal effusivity; rho density, c specific heat, k conductivity[^R0581]
- $\varphi_f = \frac{b}{b + b_{to}} \alpha_f K(T)|\dot{v}|^{p+1}$ — Frictional heat flux share into the part; b and b_to effusivities of part and tool, alpha_f friction coefficient, K consistency, v-dot relative sliding speed, p exponent[^R0581]

# Related concepts

- [heat equation](/rate_temperature/heat-equation.md)

[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 21
