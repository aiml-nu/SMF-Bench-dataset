---
type: Defect
title: flange wrinkling
description: Flange wrinkling is buckling of the sheet flange, driven by compressive stress, that occurs in both deep drawing and spinning.
tags:
- sheet metal
- wrinkling
- flange
- deep drawing
- spinning
- buckling
sources:
- id: R0380
  resource: /references/R0380.md
  title: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flange wrinkling is buckling of the sheet flange between the blank holder and die, caused by compressive hoop stress during radial drawing [^R0380][^R0411]. It is one of the two forms of wrinkling and is analysed in the literature with bifurcation theory [^R0385]. In spinning, a similar flange buckling is a main failure mode [^R0411].

# Key facts

### Mechanism
- Flange wrinkling occurs in the flange, where the sheet is supported by the blank holder and die [^R0380].
- In spinning, flange buckling is caused by a periodic variation in curvature from roller indentation combined with compressive strains, unlike deep drawing where circumferential stress is uniform [^R0411].

### Influencing factors
- Wrinkling is more likely with higher feed ratio, thinner sheet and larger blank diameter; small blanks, thicker sheets and low feed ratios make it less likely [^R0411].
- Materials with a low strain hardening exponent delay the onset of wrinkling, and a low feed rate also delays it [^R0411].

### Behaviour and control
- Flange wrinkling is suppressed by adjusting the blank holder force [^R0380].
- Flange wrinkling requires a lower blank holding force to prevent than side-wall wrinkling because the flange is better supported by the tools [^R0385].
- Wrinkles appearing during the process may disappear towards the end, suggesting wrinkles may be removed by careful process control [^R0411].

### Analysis and classification
- Chu and Xu used the general bifurcation theory to find the critical condition for the onset of flange wrinkling and reported that the bifurcation theory gives reliable results [^R0385].
- Flange wrinkling is listed as a deep drawing defect associated with elliptical shells and forming analysis [^R0455].

# Practical guidance
- Adjust the blank holder force to suppress flange wrinkling [^R0380].
- Use a low feed rate and low feed ratio, and thicker or smaller blanks, to make wrinkling less likely [^R0411].
- Apply careful process control, since wrinkles may disappear towards the end of the process [^R0411].

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [bifurcation theory](/formability_failure/bifurcation-theory.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [feed ratio](/process_design_simulation/feed-ratio.md)
- [spinning ratio](/formability_failure/spinning-ratio.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)

[^R0380]: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM (2019), p. 1
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1
[^R0411]: A review of the mechanics of metal spinning (2010), p. 11, 16, 18, 19
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 413
