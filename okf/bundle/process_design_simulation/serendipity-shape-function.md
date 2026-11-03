---
type: Practice
title: serendipity shape function
description: Shape function family giving fewer degrees of freedom than Lagrange elements for structured meshes, with similar accuracy but lower tolerance to strong mesh distortion.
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

Shape function family giving fewer degrees of freedom than Lagrange elements for structured meshes, with similar accuracy but lower tolerance to strong mesh distortion.

# Key facts

- Serendipity elements generate significantly fewer degrees of freedom for structured meshes and are almost as accurate as Lagrange elements; Lagrange elements are less sensitive to strong mesh distortion.[^R0077]
- Serendipity and Lagrange shape functions differ only for quadrilateral, hexahedral, prism and pyramid elements of order higher than 1.[^R0077]

# Related concepts

- [shape function order](/process_design_simulation/shape-function-order.md)
- [lagrange shape function](/process_design_simulation/lagrange-shape-function.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 62
