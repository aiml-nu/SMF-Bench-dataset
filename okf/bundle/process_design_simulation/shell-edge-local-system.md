---
type: Practice
title: shell edge local system
description: Edge-aligned local coordinates used for edge loads and constraints on shell boundaries.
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

Edge-aligned local coordinates used for edge loads and constraints on shell boundaries.

# Key facts

- The edge local system has x along the edge, z equal to the shell normal and y in the shell plane formed by z cross x, so the three axes are orthogonal.[^R0077]
- At a boundary shared by several faces the normal may be ambiguous; the default is to use the face with lowest number to define the edge normal.[^R0077]

# Related concepts

- [shell local coordinate system](/process_design_simulation/shell-local-coordinate-system.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 601
