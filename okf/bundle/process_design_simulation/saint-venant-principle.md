---
type: Model
title: saint venant principle
description: Principle stating that statically equivalent load systems produce the same stresses far from the load, so local details of load application affect only the region near the load.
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

Principle stating that statically equivalent load systems produce the same stresses far from the load, so local details of load application affect only the region near the load.

# Key facts

- Point or edge loads are singular because points and lines have no area, so the computed stress becomes infinite at the load location.[^R0077]
- According to St. Venant's principle, statically equivalent force systems produce the same stresses except in the immediate region where the loads are applied.[^R0077]
- Good modeling practice is to avoid singular loads because the size of the singular region is difficult to estimate; singular loads should be avoided altogether with elastoplastic or creep materials.[^R0077]

# Related concepts

- [singular load](/process_design_simulation/singular-load.md)
- [stress concentration](/formability_failure/stress-concentration.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 74, 75
