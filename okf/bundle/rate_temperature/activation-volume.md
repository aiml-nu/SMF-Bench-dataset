---
type: Property
title: activation volume
description: Parameter describing how strongly thermally activated dislocation motion depends on stress; in this model it scales with the cube of the Burgers vector.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Parameter describing how strongly thermally activated dislocation motion depends on stress; in this model it scales with the cube of the Burgers vector.

# Key facts

- The activation volume is proportional to the cube of the Burgers vector, V = c3 b^3, with c3 a constant.[^R0003]

# Equations

- $V_\alpha=c_3 b^3$ — Activation volume; c3 adjusting constant, b Burgers vector[^R0003]

# Related concepts

- [peierls barrier](/rate_temperature/peierls-barrier.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 43
