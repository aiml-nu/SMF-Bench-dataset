---
type: Practice
title: rigid body motion suppression
description: Minimal set of constraints that removes rigid body modes without generating reaction forces for self-equilibrating loads.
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

Minimal set of constraints that removes rigid body modes without generating reaction forces for self-equilibrating loads.

# Key facts

- The rigid motion suppression constraints are chosen so that no reaction forces arise if the external loads are self-equilibrating.[^R0077]
- Depending on interface and dimension, the constraint is applied at one, two, or three points automatically picked from the selection.[^R0077]
- Each physically disconnected object requires its own rigid motion suppression node.[^R0077]

# Related concepts

- [fixed constraint](/process_design_simulation/fixed-constraint.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 523, 524
