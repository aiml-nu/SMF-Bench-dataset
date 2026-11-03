---
type: Operation
title: lagrange multiplier method
description: Constrained variational technique where an extra unknown field enforces contact or incompressibility in weak (average) form; the multiplier can be interpreted as a reaction force or the negative pressure.
tags: []
sources:
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Constrained variational technique where an extra unknown field enforces contact or incompressibility in weak (average) form; the multiplier can be interpreted as a reaction force or the negative pressure.

# Key facts

- For incompressible flow the Lagrange multiplier equals the negative pressure, lambda = -p, so it recovers the pressure field.[^R0551]
- For contact the multiplier is interpreted as the reaction force, which must be negative; with piecewise constant multipliers the constraint is imposed as an average over each element boundary in contact.[^R0551]
- The drawback is the additional unknown field defined per element on the contact boundary, which increases problem size.[^R0551]

# Equations

- $\Pi(v,\lambda)=\Pi(v)+\int_{\Omega} \lambda\,\mathrm{div}(v)\,dV$ — Functional with incompressibility constraint; lambda is the Lagrange multiplier (= -p).[^R0551]

# Related concepts

- [incompressibility](/process_design_simulation/incompressibility.md)
- [contact condition](/tribology/contact-condition.md)
- [mini-element](/process_design_simulation/mini-element.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 7, 8, 10, 11
