---
type: Property
title: thickness inhomogeneity index
description: Index of sheet thickness irregularity caused by surface roughening, computed from the thickness at ridges and valleys; higher values mean more uniform thickness.
tags: []
sources:
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Index of sheet thickness irregularity caused by surface roughening, computed from the thickness at ridges and valleys; higher values mean more uniform thickness.

# Key facts

- Thickness irregularity is defined as the ratio of valley thickness to ridge thickness, equal to one minus twice the maximum roughness height divided by the thickness.[^R0517]
- A higher thickness irregularity index indicates smaller thickness inhomogeneity.[^R0517]

# Equations

- $\chi = \frac{t'}{t} = 1 - \frac{2R_t}{t}$ — chi is thickness irregularity; t' is valley thickness; t is ridge thickness; Rt is maximum roughness height[^R0517]

# Related concepts

- [surface roughening](/formability_failure/surface-roughening.md)
- [maximum roughness height](/testing_characterisation/maximum-roughness-height.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 9
