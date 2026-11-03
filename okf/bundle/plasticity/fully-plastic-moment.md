---
type: Property
title: fully plastic moment
description: The maximum bending moment a fully yielded sheet section can carry, about 1.5 times the yield moment for a rectangular section.
tags:
- plasticity
- bending
- fully plastic moment
- sheet metal
- yield moment
- rigid perfectly plastic
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The fully plastic moment is the bending moment carried by a section once the whole cross-section has yielded. It is the maximum moment a fully yielded section can sustain and is used in rigid perfectly plastic bending models. For a rectangular section it equals 3/2 of the moment at first yield.[^R0151][^R0563][^R0572]

# Key facts
- For a rectangular section the fully plastic moment is 3/2 of the moment at first yield.[^R0151]
- The ratio of fully plastic moment to limiting elastic moment is 3/2.[^R0563]
- For a rigid, perfectly plastic sheet bent without tension, the fully plastic moment per unit width is M_p = S t^2/4, where S is the plane strain flow stress and t is the thickness.[^R0563]
- For a rigid perfectly plastic sheet, the fully plastic moment is reached when the entire section has yielded.[^R0572]
- Through-thickness stress changes from linear elastic, to elastic-plastic, and finally to a uniform yield stress across the section at full plasticity.[^R0151]

# Equations
- $M_p = \frac{S t^2}{4}$, where $M_p$ is the fully plastic moment per unit width, $S$ is the plane strain flow stress, and $t$ is the sheet thickness.[^R0563]
- $M_p = \frac{3}{2} M_y$ for a rectangular section, where $M_y$ is the moment at first yield.[^R0151][^R0563]

# Related concepts

- [elastic-plastic bending moment](/springback_residual/elastic-plastic-bending-moment.md)
- [yield strength](/plasticity/yield-strength.md)
- [elastic bending](/springback_residual/elastic-bending.md)
- [rigid perfectly plastic model](/plasticity/rigid-perfectly-plastic-model.md)
- [bending moment](/springback_residual/bending-moment.md)
- [bending](/plasticity/bending.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 58, 60
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7, 13
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 4
