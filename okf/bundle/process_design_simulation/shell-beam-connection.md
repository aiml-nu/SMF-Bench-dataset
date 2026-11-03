---
type: Practice
title: shell-beam connection
description: Coupling node transferring motion between shell edges or boundaries and beam edges or points, with options for shared, parallel, and point-connected geometry.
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

Coupling node transferring motion between shell edges or boundaries and beam edges or points, with options for shared, parallel, and point-connected geometry.

# Key facts

- For shell and beam parallel edges the default parallelism tolerance is 1 degree, and the edges are connected only where they are parallel within this tolerance.[^R0077]
- For the automatic distance option, the connection distance is set from the beam cross section property beam.re.[^R0077]

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 862
