---
type: Property
title: body load
description: Volumetric load applied to domains, given as force per unit volume, total force, or force per unit area for 2D models.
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

Volumetric load applied to domains, given as force per unit volume, total force, or force per unit area for 2D models.

# Key facts

- Force per unit volume is in N/m3; for total force the program divides the total by domain volume to obtain the body load.[^R0077]
- For 2D components with force per unit area, the equivalent force per unit volume is the force divided by thickness.[^R0077]

# Related concepts

- [gravity load](/process_design_simulation/gravity-load.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 525
