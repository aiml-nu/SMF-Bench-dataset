---
type: Phenomenon
title: membrane tension in deep drawing
description: Tension in the cup wall that carries the punch force; it depends on wall strain, thickness and wrap around the die.
tags: []
sources:
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tension in the cup wall that carries the punch force; it depends on wall strain, thickness and wrap around the die.

# Key facts

- Wall tension is maximal when the major strain equals the hardening index n, and the tension transmitted over the die corner is reduced by friction through the exponential Capstan-type factor.[^R0576]
- The blank holder force to punch force ratio in the worked deep drawing example was about 2.6.[^R0576]

# Equations

- $T_{1,max}=\frac{2Kt_0}{\sqrt{3}}\left(\frac{2}{\sqrt{3}}n\right)^n\exp(-n)$ — maximum wall tension; K strength coefficient, t0 initial thickness, n hardening index[^R0576]
- $T_{1,O}=T_{1,B}=T_{1,max}/\exp(\mu\pi/2)$ — tension at die centre and binder given friction coefficient mu over a quarter wrap[^R0576]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)

[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 9, 10
