---
type: Property
title: blank area
description: Area of a simple polygonal blank computed from its vertex coordinates.
tags: []
sources:
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Area of a simple polygonal blank computed from its vertex coordinates.

# Key facts

- Blank area of a simple polygon with n vertices in counterclockwise order is computed by the shoelace formula.[^R0530]

# Equations

- $A_B = \frac{1}{2}\sum_{i=1}^{n}(x_i y_{i+1} - y_i x_{i+1})$ — Polygon area A_B from vertex coordinates (x_i, y_i), indices modulo n[^R0530]

# Related concepts

- [material utilisation](/economics_sustainability/material-utilization.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 4
