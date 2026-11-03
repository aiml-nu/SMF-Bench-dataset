---
type: Phenomenon
title: maximum tension and necking condition
description: For a power-law material on a proportional path, tension peaks at a strain that depends on hardening exponent and strain ratio, and only for thinning paths.
tags: []
sources:
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

For a power-law material on a proportional path, tension peaks at a strain that depends on hardening exponent and strain ratio, and only for thinning paths.

# Key facts

- Tension reaches a maximum only for processes in which the sheet thins (beta > -1).[^R0560]
- Strain at maximum tension is n/(1+beta); it is 2n for uniaxial tension and n for plane strain.[^R0560]
- Worked example: for sigma = 530 e^0.246 with 0.8 mm sheet, equal biaxial tension gives max tension about 236 kN/m and plane strain about 281 kN/m, with the same thickness 0.626 mm at maximum tension.[^R0560]

# Equations

- $\varepsilon_1^* = \frac{n}{1+\beta}$ — major strain at maximum tension; n strain-hardening index, beta strain ratio[^R0560]
- $T_1 = \text{const}\,\varepsilon_1^n \exp[-(1+\beta)\varepsilon_1]$ — major tension versus major strain for a power-law material[^R0560]

# Related concepts

- [sheet tension](/springback_residual/sheet-tension.md)
- [necking](/formability_failure/necking.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 13, 14
