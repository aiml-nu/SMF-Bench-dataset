---
type: Property
title: gradient of minor strain
description: Spatial rate of change of minor strain over neighbouring nodes, giving local neighbourhood information.
tags: []
sources:
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Spatial rate of change of minor strain over neighbouring nodes, giving local neighbourhood information.

# Key facts

- The magnitude of the gradient of minor strain is included as a feature to describe how strongly minor strain varies in the neighbourhood of each node.[^R0519]

# Equations

- $|\nabla\varepsilon_{min}| = \sqrt{(\partial\varepsilon_{min}/\partial x)^2 + (\partial\varepsilon_{min}/\partial y)^2}$ — Magnitude of the in-plane gradient of minor strain at a node[^R0519]

# Related concepts

- [minor strain](/plasticity/minor-strain.md)
- [hessian matrix of minor strain](/formability_failure/hessian-matrix-of-minor-strain.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 9
