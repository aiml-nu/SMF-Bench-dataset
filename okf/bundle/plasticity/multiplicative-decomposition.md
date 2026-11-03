---
type: Model
title: multiplicative decomposition
description: Finite-deformation split of the total deformation gradient into an inelastic part followed by an elastic part, used to isolate elastic strain from plasticity, thermal expansion and other inelastic effects.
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

Finite-deformation split of the total deformation gradient into an inelastic part followed by an elastic part, used to isolate elastic strain from plasticity, thermal expansion and other inelastic effects.

# Key facts

- In finite deformation the total deformation gradient is F = Fel Finel; the inelastic part acts first and the elastic part follows, so the order of multiplication matters.[^R0077]
- In a small-strain analysis the elastic strain is simply the total strain minus the sum of inelastic strains (additive decomposition), which may also be used for large deformation if strains are small.[^R0077]
- Multiplicative decomposition is needed for finite deformation because the different inelastic contributions may not commute; the order of contributions follows the subnode order in the model tree.[^R0077]
- When the inelastic contribution is a pure isotropic volume change (as for thermal expansion and hygroscopic swelling) the order of application does not matter.[^R0077]

# Equations

- $F = F_{el} F_{inel}$ — Total deformation gradient equals elastic deformation after inelastic deformation[^R0077]
- $F_{el} = F F_{inel}^{-1}$ — Elastic deformation gradient obtained by removing the inelastic part[^R0077]
- $J = J_{el} J_{inel}$ — Total volume ratio equals product of elastic and inelastic volume ratios[^R0077]

# Related concepts

- [deformation gradient](/plasticity/deformation-gradient.md)
- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [plastic strain](/plasticity/plastic-strain.md)
- [thermal strain](/rate_temperature/thermal-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 213, 214, 215
