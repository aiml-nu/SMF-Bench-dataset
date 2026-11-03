---
type: Property
title: kolosov constant
description: Combined plane elasticity parameter that unifies plane strain and plane stress equations through a single constant related to Poisson's ratio.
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

Combined plane elasticity parameter that unifies plane strain and plane stress equations through a single constant related to Poisson's ratio.

# Key facts

- Plane strain and plane stress can be combined into one formulation by defining Kolosov's constant kappa in terms of Poisson's ratio nu, so that only one set of equations needs to be derived.[^R0119]

# Equations

- $\kappa = 3-4\nu \ (\text{plane strain}), \quad \kappa = \frac{3-\nu}{1+\nu} \ (\text{plane stress})$ — Kolosov's constant kappa for plane strain and plane stress respectively; nu is Poisson's ratio.[^R0119]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)

[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 19, 20
