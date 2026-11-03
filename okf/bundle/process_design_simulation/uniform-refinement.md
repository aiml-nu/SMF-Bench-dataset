---
type: Operation
title: uniform refinement
description: Mesh refinement by systematic subdivision of all elements, giving a reference sequence of meshes to compare against adaptive refinement.
tags: []
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mesh refinement by systematic subdivision of all elements, giving a reference sequence of meshes to compare against adaptive refinement.

# Key facts

- Uniform refinement subdivides every element at each step, so element count grows roughly fourfold per step (288, 1152, 4608, 18432, 73728 for the holed plate).[^R0051]

# Related concepts

- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)
- [convergence rate](/testing_characterisation/convergence-rate.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 144, 145
