---
type: Operation
title: implicit time integration
description: Time integration requiring iterative solution of linearized equations; suits long-duration loading with no tight time-step limit.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time integration requiring iterative solution of linearized equations; suits long-duration loading with no tight time-step limit.

# Key facts

- Implicit algorithms linearize at a point and iterate to the correct solution; they require matrix inversion but are not restricted by the explicit time step limit, suiting problems with long load duration.[^R0147]

# Related concepts

- [explicit time integration](/process_design_simulation/explicit-time-integration.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 36, 37
