---
type: Property
title: hessian matrix of minor strain
description: Matrix of second spatial derivatives of minor strain whose magnitude describes local curvature of the strain field.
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

Matrix of second spatial derivatives of minor strain whose magnitude describes local curvature of the strain field.

# Key facts

- The gradient and Hessian give information on how steeply the minor strain increases or decreases around a node.[^R0519]

# Equations

- $|Hess(\varepsilon_{min})| = \sqrt{(\partial^2\varepsilon_{min}/\partial x^2)^2 + 2(\partial^2\varepsilon_{min}/\partial x\partial y)^2 + (\partial^2\varepsilon_{min}/\partial y^2)^2}$ — Magnitude of the Hessian of minor strain at a node[^R0519]

# Related concepts

- [minor strain](/plasticity/minor-strain.md)
- [gradient of minor strain](/formability_failure/gradient-of-minor-strain.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 6, 9
