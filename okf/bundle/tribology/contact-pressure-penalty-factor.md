---
type: Property
title: contact pressure penalty factor
description: Stiffness-like parameter controlling how hard a contact interface resists interference in penalty and augmented Lagrangian contact formulations.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stiffness-like parameter controlling how hard a contact interface resists interference in penalty and augmented Lagrangian contact formulations.

# Key facts

- In the augmented Lagrangian method the penalty factor controls how hard the interface is during iterations but does not affect the converged result; a larger value converges faster but less stably, and too large a value can cause convergence difficulties, especially with large interference.[^R0077]
- In the penalty method the penalty factor is the actual stiffness of a spring inserted between the contact boundaries.[^R0077]
- The default penalty factor is the characteristic stiffness divided by the minimum element size on the destination boundary, so it accounts for material stiffness and mesh size at the contact surface.[^R0077]
- Relaxation multiplies the penalty factor by an initial relaxation factor (default 0.005) in the first iteration, and the factor is gradually increased to full value over a default of 4 iterations with relaxation.[^R0077]

# Equations

- $p_n = \frac{E_{char}}{h_{min,dst}}$ — Default contact pressure penalty factor; E_char is the characteristic stiffness of the destination material and h_min,dst is the minimum element size on the destination boundary.[^R0077]

# Related concepts

- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)
- [penalty method](/process_design_simulation/penalty-method.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 568, 569
