---
type: Model
title: minkowski sum
description: Computational geometry construction used to detect blank overlap and compute strip pitch and width for a blank repeated on a strip.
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

Computational geometry construction used to detect blank overlap and compute strip pitch and width for a blank repeated on a strip.

# Key facts

- A polygon-polygon overlap query reduces to a point-in-polygon query: two blanks A and B overlap if the Minkowski sum A plus (-B) contains the origin.[^R0530]
- For blank layout the relevant sum is A plus (-A); the distance from the origin to its perimeter in a given direction equals the pitch of blanks on a strip in that direction.[^R0530]
- The strip width for an orientation is the maximum perpendicular distance from the strip axis to the perimeter of the Minkowski sum.[^R0530]
- Joshi and Sudit's obstacle space is closely related to the Minkowski sum; the Minkowski sum approach jointly finds orientation and strip width.[^R0530]

# Equations

- $A \oplus B = \{a+b \mid a \in A,\ b \in B\}$ — Minkowski sum of point sets A and B[^R0530]

# Related concepts

- [pitch](/process_design_simulation/progression.md)
- [strip width](/process_design_simulation/strip-width.md)
- [blank orientation](/process_design_simulation/blank-orientation.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 3, 4
