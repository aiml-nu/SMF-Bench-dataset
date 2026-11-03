---
type: Equation
title: equilibrium equations for shell
description: Normal and meridional force balances for an axisymmetric shell element, relating pressure, curvature and tension gradients.
tags: []
sources:
- id: R0564
  resource: /references/R0564.md
  title: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Normal and meridional force balances for an axisymmetric shell element, relating pressure, curvature and tension gradients.

# Key facts

- The normal equilibrium equation states that pressure equals the hoop tension over its radius of curvature plus the meridional tension over its radius of curvature.[^R0564]
- The meridional equilibrium equation contains friction-free tangential forces and neglects tooling friction.[^R0564]

# Equations

- $p = \frac{T_\theta}{\rho_1} + \frac{T_\phi}{\rho_2}$ — Normal force balance: p is contact pressure, T_theta and T_phi are hoop and meridional tensions, rho_1 and rho_2 are principal radii of curvature.[^R0564]
- $\frac{dT_\phi}{dr} - T_\theta - \frac{T_\phi}{r}\cdot\frac{}{}=0$ — Meridional force balance written in terms of radius r; r is the radial coordinate of the element.[^R0564]
- $r = \rho_1 \sin\phi$ — Geometric relation between radius r, principal radius rho_1 and meridian angle phi from the axis.[^R0564]

# Related concepts

- [axisymmetric shell](/process_design_simulation/axisymmetric-shell.md)
- [effective tension](/plasticity/effective-tension.md)

[^R0564]: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3, 4, 9
