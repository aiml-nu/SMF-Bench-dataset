---
type: Property
title: damping ratio
description: The ratio of actual damping to critical damping for a single degree of freedom vibrating system. It is the most common way damping is reported in the literature.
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

The ratio of actual damping to critical damping for a single degree of freedom vibrating system. It is the most common way damping is reported in the literature.

# Key facts

- The damping ratio is zeta = c / c_critical, where c is the viscous damping coefficient and c_critical is the critical damping value.[^R0077]
- A damping ratio of 1 means critical damping; the literature more commonly reports damping ratio values than the raw damping coefficient c.[^R0077]
- Damping ratio can be related to logarithmic decrement, quality factor and loss factor; for light damping, logarithmic decrement is about 2*pi*zeta and loss factor is about 2*zeta.[^R0077]

# Equations

- $\zeta = \frac{c}{c_{critical}}$ — Damping ratio zeta, with c the damping coefficient and c_critical the critical damping coefficient.[^R0077]
- $\delta_d \approx 2\pi\zeta$ — Logarithmic decrement delta_d, approximated for light damping (zeta much less than 1).[^R0077]

# Related concepts

- [rayleigh damping](/rate_temperature/rayleigh-damping.md)
- [loss factor damping](/rate_temperature/loss-factor-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 120, 121
