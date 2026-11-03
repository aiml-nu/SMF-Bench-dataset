---
type: Property
title: normal plastic anisotropy ratio
description: The normal plastic anisotropy ratio (R-value) is the ratio of width to thickness plastic strain in tension, and its sheet average measures resistance to thinning and deep drawability.
tags:
- anisotropy
- r-value
- deep drawing
- thinning
- sheet metal
- plastic strain
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The normal plastic anisotropy ratio, or R-value, is the ratio of width strain to thickness strain in a uniaxial tensile test [^R0572]. An R-value above unity means width strain exceeds thickness strain, indicating resistance to thinning [^R0556]. The average R value over the sheet plane (three rolling directions) is used as the measure of deep drawability [^R0412][^R0556].

# Key facts

### Definition and meaning
- The R-value is the ratio of width to thickness plastic strains in a uniaxial tensile test [^R0572].
- An R-value above unity means width strain exceeds thickness strain in tension, indicating resistance to thinning [^R0556].
- A higher average R is desirable for deep drawing because it reflects greater resistance to thinning [^R0412].

### Effect on forming
- A high normal anisotropy ratio allows deeper parts to be drawn [^R0556].
- A high normal anisotropy ratio may reduce wrinkling in shallow, smoothly contoured panels such as autobody outer panels [^R0556].

# Equations
- Normal anisotropy (average R): $\bar R = \frac{R_0 + 2R_{45} + R_{90}}{4}$, where $\bar R$ is the average normal anisotropy, and $R_0$, $R_{45}$, $R_{90}$ are the plastic strain ratios at 0, 45 and 90 degrees to the rolling direction [^R0412][^R0556].
- R-value from constant volume: $R=\frac{\ln(w/w_0)}{\ln(w_0l_0/(wl))}$, where $w_0$, $w$ are initial and current width, $l_0$, $l$ are initial and current gauge length, and the ratio is width strain divided by thickness strain [^R0556].

# Related concepts

- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [earing](/quality_defects/earing.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 23, 27, 29
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 9, 11
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 4
