---
type: Test Method
title: mesh convergence in plasticity simulation
description: Procedure to check whether numerical solutions converge with refinement; error measures are computed between successive mesh sizes.
tags: []
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Procedure to check whether numerical solutions converge with refinement; error measures are computed between successive mesh sizes.

# Key facts

- Convergence was tested with meshes of 10000, 20000 and 40000 elements, comparing successive solutions via L2-type error measures of the plastic distortion.[^R0008]
- Solutions with non-monotone equations of state showed lack of mesh convergence at high wave number initial conditions, whereas the model without non-monotone terms converged.[^R0008]

# Related concepts

- [non-monotone equation of state](/hardening_microstructure/non-monotone-equation-of-state.md)
- [dislocation transport](/hardening_microstructure/dislocation-transport.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 35, 36
