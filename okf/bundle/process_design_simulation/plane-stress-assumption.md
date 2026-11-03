---
type: Model
title: plane stress assumption
description: Constitutive assumption for shells that the stress normal to the shell surface is zero, so the normal strain is not needed.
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

Constitutive assumption for shells that the stress normal to the shell surface is zero, so the normal strain is not needed.

# Key facts

- The constitutive relation for shell elements is a plane stress assumption, as is customary in shell theory, making the normal strain component irrelevant.[^R0077]
- Solving for out-of-plane strain components is an optional advanced formulation that is more computationally expensive than the default explicit computation from stress.[^R0077]

# Related concepts

- [shell midsurface kinematics](/process_design_simulation/shell-midsurface-kinematics.md)
- [shell stress and force computation](/process_design_simulation/shell-stress-and-force-computation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 592, 616
