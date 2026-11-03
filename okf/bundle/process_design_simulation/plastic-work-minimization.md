---
type: Model
title: plastic work minimization
description: Energy-based approach predicting deformation length by minimizing the sum of bending and stretching plastic work in a roll station under a rigid perfectly plastic assumption.
tags: []
sources:
- id: R0408
  resource: /references/R0408.md
  title: The prediction of deformation length in cold roll-forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Energy-based approach predicting deformation length by minimizing the sum of bending and stretching plastic work in a roll station under a rigid perfectly plastic assumption.

# Key facts

- Total plastic work per unit length is the sum of bending work and stretching work, and the deformation length is found by minimizing it via the Euler equation.[^R0408]
- Because the model is rigid perfectly plastic, the minimized deformation length is independent of yield stress and Young's modulus; an elastic-plastic stretching model only scales energy by a constant factor and leaves the length unchanged.[^R0408]

# Equations

- $W_b = \tfrac{1}{4} Y t^2 \theta$ — Plastic bending work per unit length of one bend, with Y yield stress, t thickness, theta fold angle.[^R0408]
- $W_t = W_b + W_s$ — Total plastic work per unit length equals bending work plus stretching work.[^R0408]

# Related concepts

- [deformation length](/process_design_simulation/deformation-length.md)
- [rigid perfectly plastic model](/plasticity/rigid-perfectly-plastic-model.md)
- [bending work](/plasticity/bending-work.md)

[^R0408]: The prediction of deformation length in cold roll-forming (1984), p. 3, 4, 5, 6
