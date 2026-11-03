---
type: Practice
title: rigid motion suppression
description: Procedure to add minimal constraints that remove rigid body modes without introducing reaction forces for balanced loads.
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

Procedure to add minimal constraints that remove rigid body modes without introducing reaction forces for balanced loads.

# Key facts

- In 3D with translational degrees of freedom, six constraints are needed: fix one point fully, constrain a second point in two directions, and constrain a third point in one direction, using three non-collinear points.[^R0077]
- In 2D with translational degrees of freedom, three constraints are needed: fix one point in both directions and constrain a second point orthogonal to the line joining them.[^R0077]
- In a Beam interface a single point is constrained in all six degrees of freedom in 3D.[^R0077]

# Related concepts

- [distributed load](/process_design_simulation/distributed-load.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 384, 385, 386
