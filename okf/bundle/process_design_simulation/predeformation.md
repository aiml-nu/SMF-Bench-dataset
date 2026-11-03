---
type: Property
title: predeformation
description: Offset so that spring forces are zero at non-zero spring extension, representing an unstressed state different from the geometry.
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

Offset so that spring forces are zero at non-zero spring extension, representing an unstressed state different from the geometry.

# Key facts

- Predeformation makes spring forces non-zero at zero displacement, so the unstressed spring state can differ from the modelled geometry.[^R0077]
- The predeformation value can change during simulation and is not an initial value.[^R0077]

# Related concepts

- [spring foundation](/process_design_simulation/spring-foundation.md)
- [thin elastic layer](/process_design_simulation/thin-elastic-layer.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 542, 543
