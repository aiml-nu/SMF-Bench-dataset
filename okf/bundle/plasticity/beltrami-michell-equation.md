---
type: Equation
title: beltrami-michell equation
description: Compatibility-based equation in stresses for plane problems, obtained by combining the constitutive law, equilibrium and strain compatibility.
tags: []
sources:
- id: R0119
  resource: /references/R0119.md
  title: Two-Dimensional Formulation (plane strain/plane stress)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Compatibility-based equation in stresses for plane problems, obtained by combining the constitutive law, equilibrium and strain compatibility.

# Key facts

- The Beltrami-Michell equation is obtained by combining the constitutive law, equilibrium equations and strain compatibility, and it differs between plane strain and plane stress only through an elastic-constant coefficient.[^R0119]

# Equations

- $\nabla^2(\sigma_x+\sigma_y) = -\frac{1}{1-\nu}\left(\frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}\right)$ — Plane strain Beltrami-Michell equation in terms of the sum of in-plane normal stresses, with nu Poisson's ratio and F body force components.[^R0119]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [airy stress function](/process_design_simulation/airy-stress-function.md)

[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 8, 15
