---
type: Property
title: nesting efficiency
description: Fraction of coil area used by arranging part outlines tightly; improves as more parts with compatible geometries are available to nest together.
tags: []
sources:
- id: R0543
  resource: /references/R0543.md
  title: Scrap, carbon and cost savings from the adoption of flexible nested blanking
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fraction of coil area used by arranging part outlines tightly; improves as more parts with compatible geometries are available to nest together.

# Key facts

- Optimised nesting in blanking has achieved yields of up to 95% for multiple irregular parts, with yield rising as more components are available to nest.[^R0543]
- Nesting efficiency depends strongly on part geometry; in the model, the probability of a nesting match rises with group size N, reaching about 50% at N=25.[^R0543]

# Equations

- $p(\text{match}) = 1 - e^{-k_1 (N-1)}$ — Probability that a part in a group of N parts finds a nesting match; k1 = 0.03 is a shape parameter.[^R0543]

# Related concepts

- [flexible nested blanking](/tooling_equipment/flexible-nested-blanking.md)
- [blanking](/tooling_equipment/blanking.md)
- [yield](/economics_sustainability/yield.md)

[^R0543]: Scrap, carbon and cost savings from the adoption of flexible nested blanking (2019), p. 2, 6
