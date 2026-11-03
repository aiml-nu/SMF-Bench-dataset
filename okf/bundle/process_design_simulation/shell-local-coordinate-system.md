---
type: Practice
title: shell local coordinate system
description: Rules for defining the local in-plane directions of a shell from material orientation, used for orthotropic material data and stress output.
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

Rules for defining the local in-plane directions of a shell from material orientation, used for orthotropic material data and stress output.

# Key facts

- The local z direction is the positive shell normal; the local x direction is the projection of the first material direction onto the shell surface, or the second material direction if the first is nearly normal (dot product above 0.99) to the surface.[^R0077]
- For isotropic materials the local system only changes the stress output directions, while orthotropic and anisotropic materials need only the projected in-plane directions to be right.[^R0077]
- Local stress components can become discontinuous on curved shells where the material x direction becomes perpendicular to the shell surface.[^R0077]

# Related concepts

- [orthotropic material](/plasticity/orthotropic-material.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 600, 601
