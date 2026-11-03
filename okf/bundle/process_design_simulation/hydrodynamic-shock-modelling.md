---
type: Model
title: hydrodynamic shock modelling
description: Shock waves in metals are modelled with the hydrodynamic assumption; yield strength must be added for realistic results.
tags: []
sources:
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Shock waves in metals are modelled with the hydrodynamic assumption; yield strength must be added for realistic results.

# Key facts

- In the hydrodynamic assumption the shear modulus of the metal is taken as zero, so the metal behaves as a liquid; this is only valid at pressures well above the dynamic flow stress.[^R0422]
- Simulating explosive contact on copper with a hydrodynamic assumption gave unrealistically large cratering, so a yield surface such as von Mises must be included.[^R0422]
- Artificial viscosity smooths the shock front so it can be treated by finite difference codes.[^R0422]

# Related concepts

- [shock wave in metal](/hardening_microstructure/shock-wave-in-metal.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [finite difference method](/process_design_simulation/finite-difference-method.md)

[^R0422]: Applications and capabilities of explosive forming (2002), p. 21, 23
