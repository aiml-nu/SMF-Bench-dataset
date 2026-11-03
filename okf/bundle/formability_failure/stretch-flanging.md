---
type: Operation
title: stretch flanging
description: Flanging of a partial hole; edge strain must stay below A80 since this criterion is not conservative.
tags: []
sources:
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flanging of a partial hole; edge strain must stay below A80 since this criterion is not conservative.

# Key facts

- Maximum strain at the hole edge is ln(R2/R1), with R1 the initial hole radius and R2 the radius after flanging; this must be below A80, which is not a conservative criterion.[^R0486]
- If the flange is later hemmed 180 degrees, the final strain is twice the calculated value.[^R0486]

# Equations

- $\varepsilon = \ln\left(\frac{R_2}{R_1}\right)$ — Edge strain in stretch flanging or hole expansion; R1 initial hole radius, R2 radius after flanging.[^R0486]

# Related concepts

- [hole expansion](/formability_failure/hole-expansion.md)
- [hemming](/tooling_equipment/hemming.md)

[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 10, 12
