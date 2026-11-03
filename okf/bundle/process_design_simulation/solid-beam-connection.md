---
type: Practice
title: solid-beam connection
description: Coupling node transferring solid boundary motion to beam points, with rigid or flexible method options and default search distance set by the beam section height.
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

Coupling node transferring solid boundary motion to beam points, with rigid or flexible method options and default search distance set by the beam section height.

# Key facts

- The flexible version adds three extra degrees of freedom to each beam point, which improves accuracy but can underconstrain a very coarse solid mesh.[^R0077]
- The default connection distance is half the beam section height, and the default connection tolerance is 0.5% of the beam height.[^R0077]

# Related concepts

- [mesh](/process_design_simulation/mesh.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 860
