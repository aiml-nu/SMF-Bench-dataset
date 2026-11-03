---
type: Property
title: roughness average Ra
description: Arithmetic mean of absolute profile height deviations from the mean line over the evaluation length, the most widely used surface roughness parameter.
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

Arithmetic mean of absolute profile height deviations from the mean line over the evaluation length, the most widely used surface roughness parameter.

# Key facts

- Ra is the arithmetic average of the absolute profile height deviations from the mean line within the evaluation length.[^R0517]

# Equations

- $R_a = \frac{1}{L}\int_0^L |Z(x)|\,dx$ — Ra is average roughness; L is evaluation length; Z(x) is profile height deviation at position x[^R0517]
- $R_a = (|Z_1|+|Z_2|+\dots+|Z_N|)/N$ — discrete approximation of Ra over N sampled points with deviations Zi[^R0517]

# Related concepts

- [maximum roughness height](/testing_characterisation/maximum-roughness-height.md)
- [surface roughening](/formability_failure/surface-roughening.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 8
