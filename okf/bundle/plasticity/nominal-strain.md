---
type: Property
title: nominal strain
description: Engineering strain defined as relative change in length; not additive.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Engineering strain defined as relative change in length; not additive.

# Key facts

- Nominal strain is e = (l - l0)/l0; it is approximately equal to true strain for small deformations but significantly larger than true strain at large strains (e.g. 0.5 nominal corresponds to about 0.41 true).[^R0317]
- Nominal strains cannot be added for successive forming stages, unlike true strains.[^R0317]

# Equations

- $e=\frac{l-l_0}{l_0}$ — Nominal strain; l is current length, l0 initial length[^R0317]

# Related concepts

- [true strain](/plasticity/true-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 70, 71, 72
