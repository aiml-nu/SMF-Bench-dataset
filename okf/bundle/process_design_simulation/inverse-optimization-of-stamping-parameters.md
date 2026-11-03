---
type: Operation
title: inverse optimization of stamping parameters
description: Using a trained, frozen surrogate network with gradient methods to find process parameters that achieve target quality metrics.
tags: []
sources:
- id: R0148
  resource: /references/R0148.md
  title: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Using a trained, frozen surrogate network with gradient methods to find process parameters that achieve target quality metrics.

# Key facts

- Trained network weights are frozen during optimization while parameters are updated using the gradient-based mechanics of training.[^R0148]
- Optimizing draw-in alone gave a MAPE of 1.8% relative to nominal draw-in, but some optimized sets still had MFA values above one.[^R0148]
- Removing parameter range constraints allowed the model to find acceptable unsplit solutions that manual tuning had found outside the original data ranges.[^R0148]

# Related concepts

- [surrogate model](/process_design_simulation/surrogate-model.md)
- [splitting](/formability_failure/splitting.md)
- [max failure advanced criterion](/formability_failure/max-failure-advanced-criterion.md)

[^R0148]: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746) (2025), p. 13, 14, 16, 17
