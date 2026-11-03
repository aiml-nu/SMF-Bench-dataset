---
type: Practice
title: straight edge constraint
description: Constraint forcing the nodes of a truss edge to lie on the straight line between its end points, needed when higher-order shape functions are used.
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

Constraint forcing the nodes of a truss edge to lie on the straight line between its end points, needed when higher-order shape functions are used.

# Key facts

- The straight edge constraint is added by default for truss edges unless linear shape functions are used, and it removes the need for a mesh with only one element per edge.[^R0077]
- Cables that are allowed to sag must not use the straight edge constraint, which is disabled by default with first order shape functions.[^R0077]
- The straight edge constraint increases solution time, especially for large 3D and transient problems.[^R0077]

# Related concepts

- [truss element](/process_design_simulation/truss-element.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 790, 804
