---
type: Property
title: penalty factor
description: Numerical or stiffness parameter of the contact node that controls convergence and penetration in contact solutions.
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

Numerical or stiffness parameter of the contact node that controls convergence and penetration in contact solutions.

# Key facts

- If the iteration fails in the first iterations, lower the penalty parameters; if convergence is very slow, consider increasing the maximum penalty value.[^R0077]
- Increasing the penalty factor too far can produce an ill-conditioned Jacobian and Newton convergence problems, often seen as a damping factor below 1 for many iterations.[^R0077]
- If steady but slow convergence of contact variables is observed, increasing the penalty factor by a factor of 2 to 5 may help.[^R0077]
- Penalty relaxation softens the penalty factor at the start of each step and increases it over the first four iterations; it is useful only when large changes in contact state are expected.[^R0077]

# Related concepts

- [penalty method](/process_design_simulation/penalty-method.md)
- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 147, 148, 149
