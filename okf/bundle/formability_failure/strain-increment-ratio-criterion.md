---
type: Model
title: strain increment ratio criterion
description: Temporal criterion based on the ratio of major true strain increments in a necking point and an adjacent point, from Marciniak-Kuczynski theory.
tags: []
sources:
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Temporal criterion based on the ratio of major true strain increments in a necking point and an adjacent point, from Marciniak-Kuczynski theory.

# Key facts

- Necking is assumed when the ratio of major true strain increments between a necking point and an adjacent point exceeds a critical value; a value of 7 was proposed by Zhang.[^R0507]
- Results depend on the chosen point positions, the time interval and the critical value; a 0.01 s interval gave the most conservative limit strains.[^R0507]
- Results from this criterion were scattered in the uniaxial and plane strain regions because only one point in the neck was used.[^R0507]

# Equations

- $\frac{\Delta\varepsilon_{Major}^{B}}{\Delta\varepsilon_{Major}^{A}} > 7$ — Necking condition: ratio of major true strain increment at necking point B to that at adjacent point A exceeds the critical value 7.[^R0507]

# Related concepts

- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [necking criterion](/formability_failure/necking-criterion.md)
- [time-dependent necking criterion](/formability_failure/time-dependent-necking-criterion.md)

[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 5, 6, 7, 9, 12
