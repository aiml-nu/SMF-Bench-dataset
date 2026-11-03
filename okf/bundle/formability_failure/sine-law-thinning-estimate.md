---
type: Model
title: sine law thinning estimate
description: Rough approximation of sheet thinning in incremental forming borrowed from metal spinning, relating the final thickness to the initial thickness and the wall angle.
tags: []
sources:
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Rough approximation of sheet thinning in incremental forming borrowed from metal spinning, relating the final thickness to the initial thickness and the wall angle.

# Key facts

- Thinning of the sheet in ISF is usually estimated with a rough approximation, the sine law, which originates from metal spinning.[^R0269]

# Equations

- $t = t_0 \sin(90^\circ - \beta)$ — t is the final sheet thickness on the wall, t_0 is the initial sheet thickness, and beta is the wall (draw) angle between the undeformed and deformed sheet.[^R0269]

# Related concepts

- [wall angle](/formability_failure/wall-angle.md)
- [thinning](/formability_failure/sheet-thinning.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 4
