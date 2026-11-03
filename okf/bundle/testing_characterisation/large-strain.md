---
type: Property
title: large strain
description: Large strain is an alternative strain measure defined by principal stretch ratios (1+E), convenient for experimental strain analysis of sheet metal.
tags:
- large strain
- strain measure
- principal strain
- sheet metal
- strain analysis
- mohr circle
sources:
- id: R0568
  resource: /references/R0568.md
  title: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Large strains E_i are defined so that a unit cube deforms into a rectangular block with sides 1+E_1, 1+E_2 and 1+E_3 [^R0568]. They are an alternative to natural and engineering strain and are convertible to natural strains [^R0568]. They are practical for experimental strain analysis of sheet because they are equivalent to elongations, a more familiar concept than natural strain [^R0568].

# Key facts
- Principal large strains are defined from side ratios 1+E_i of a deformed unit cube [^R0568].
- Large strains convert to natural principal strains via epsilon_i = ln(1+E_i) [^R0568].
- Large strains are equivalent to elongations and are more familiar than natural strains, which makes them practical where natural strain familiarity is lacking [^R0568].
- Cartesian components of large strain form a symmetric tensor, so the Mohr circle of strain can be applied to them [^R0568].
- Disadvantage: in a proportional process the ratio of principal large strains does not stay constant, so proportional paths are not straight lines in large strain space [^R0568].

# Equations
- $\varepsilon_i = \ln(1+E_i)$: natural principal strain $\varepsilon_i$ from large principal strain $E_i$ [^R0568].
- $E_{1,2} = \frac{E_{xx}+E_{yy}}{2} \pm \sqrt{\left(\frac{E_{xx}-E_{yy}}{2}\right)^2 + E_{xy}^2}$: principal large strains $E_1, E_2$ from Cartesian components $E_{xx}, E_{yy}, E_{xy}$ [^R0568].
- $\tan 2\theta = \frac{2E_{xy}}{E_{xx}-E_{yy}}$: orientation $\theta$ of principal axes relative to the original grid axes [^R0568].

[^R0568]: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 3, 4, 5, 6
