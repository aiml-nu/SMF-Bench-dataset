---
type: Operation
title: laterally constrained sheet
description: Sheet whose sides are restrained by structure that does not move laterally, giving a plane stress case with a stiffer tensile response.
tags: []
sources:
- id: R0123
  resource: /references/R0123.md
  title: Plane Stress and Strain
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet whose sides are restrained by structure that does not move laterally, giving a plane stress case with a stiffer tensile response.

# Key facts

- A laterally constrained sheet is an excellent candidate for plane stress analysis because its sides are attached to structure that does not move laterally as the sheet is pulled.[^R0123]
- The lateral constraint makes a sheet in tension behave with an effective modulus of E over (1 minus nu squared), which is stiffer than uniaxial tension.[^R0123]

# Equations

- $\sigma_{xx}=\frac{E}{1-\nu^2}\epsilon_{xx}$ — Axial stress in a laterally constrained sheet; E Young's modulus, nu Poisson's ratio, epsilon_xx axial strain.[^R0123]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [uniaxial tension](/testing_characterisation/uniaxial-tension.md)

[^R0123]: Plane Stress and Strain (), p. 4, 5
