---
type: Equation
title: contact condition
description: 'Unilateral rigid-tool contact conditions for a material point: no penetration and zero normal stress or zero normal relative velocity during gliding.'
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

Unilateral rigid-tool contact conditions for a material point: no penetration and zero normal stress or zero normal relative velocity during gliding.

# Key facts

- For a rigid tool with level function g(x,t), contact requires the relative normal velocity to vanish while gliding: (v - v_tool)·n = 0, with n the outer tool normal.[^R0551]
- Penetration is forbidden and loss of contact is allowed; the normal relative velocity must satisfy a nonnegativity condition when the normal stress is zero.[^R0551]
- Contact is complete: if the normal stress is negative the point stays in contact (normal relative velocity zero); if the normal stress is zero the point may leave (normal relative velocity nonnegative); positive normal stress is impossible.[^R0551]
- Contact is a time discontinuity of the velocity field at onset of contact and involves unilateral conditions, making it among the most difficult issues in metal-forming simulation.[^R0551]

# Equations

- $(v - v_{tool})\cdot n = 0 \text{ if } \sigma_n<0;\quad (v - v_{tool})\cdot n \ge 0 \text{ if } \sigma_n = 0$ — Contact complementarity conditions: v relative velocity, v_tool tool velocity, n outward tool normal, sigma_n normal stress.[^R0551]

# Related concepts

- [friction law](/tribology/friction-law.md)
- [penalty method](/process_design_simulation/penalty-method.md)
- [lagrange multiplier method](/process_design_simulation/lagrange-multiplier-method.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 2, 3
