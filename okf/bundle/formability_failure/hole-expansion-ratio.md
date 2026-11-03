---
type: Property
title: hole expansion ratio
description: Hole expansion ratio is the percent increase of an initial hole's diameter at fracture, measuring a sheet's stretch-flangeability and local edge formability.
tags:
- hole expansion
- stretch flangeability
- edge formability
- punching
- sheet metal
- formability
sources:
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
- id: R0520
  resource: /references/R0520.md
  title: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hole expansion ratio (HER), also called hole expansion capacity (HEC), is the percent increase in diameter of an initial hole at fracture, usually denoted lambda. It is computed from initial and final hole diameters in a conical hole expansion test and serves as a measure of stretch-flangeability and local edge formability[^R0510][^R0509][^R0520]. Higher values indicate grades and forming methods more likely to have improved local formability[^R0510].

# Key facts

### Definition and measurement
- HER is the percentage increase of hole diameter from initial diameter D0 to final diameter Dh at fracture[^R0509].
- Edge stretchability is measured by this ratio, which is strongly affected by punching clearance, punch geometry and pre-piercing[^R0520].

### Effect of punching and hole preparation
- In the CP1200 study, a drilled reference hole had far higher HER than punched holes, showing that punching lowers stretchability[^R0520].
- A beveled punch with 3 to 6 degree bevel and 17% die clearance increased HER by about 60% compared with flat punching, and reduced maximum shearing force by more than 50% in some conditions[^R0520].
- Two-stage piercing with a shaving step raised hole expansion from 5% to 40% on a 4 mm 800 MPa complex phase steel[^R0520].
- Pre-piercing improved hole expansion 2x to 4x for the AHSS grades shown; a humped or double punch improved a 780 MPa hot-rolled steel by about 35% and 55% for 30 mm and 10 mm holes[^R0520].

### Material results and scatter
- For the DP800 sheet studied, measured HER varied from about 20% to 50%, a wide scatter that limits practical use of the test[^R0509].
- For 59 DP800 samples, experimental HER had a mean of 31.62% and standard deviation of 4.61%[^R0509].

### Correlation with other properties
- HER correlates poorly with yield and tensile strength, elongations, n-value, r-value and simple combinations of them[^R0510].
- HER shows a promising correlation with true thinning strain at fracture[^R0510].

# Equations
- $\lambda = \frac{D_h - D_0}{D_0} \times 100\%$, where $\lambda$ is the hole expansion ratio in percent, $D_h$ is the final hole diameter (at fracture) and $D_0$ is the initial hole diameter[^R0509][^R0510].

# Practical guidance
- Use a beveled punch (3 to 6 degree bevel) with about 17% die clearance, or a two-stage piercing with shaving, or pre-piercing, to improve hole expansion[^R0520][^R0520][^R0520].

# Related concepts

- [hole expansion test](/testing_characterisation/hole-expansion-test.md)
- [edge fracture](/quality_defects/edge-fracture.md)
- [uncertainty quantification](/process_design_simulation/uncertainty-quantification.md)
- [edge quality](/quality_defects/edge-quality.md)
- [starting hole diameter](/formability_failure/starting-hole-diameter.md)
- [true fracture strain](/formability_failure/true-fracture-strain.md)
- [cut edge quality](/quality_defects/cut-edge-quality.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [two-stage piercing](/tooling_equipment/two-stage-piercing.md)
- [edge stretchability](/formability_failure/edge-stretchability.md)

[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 1, 4, 12, 13
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 1, 11
[^R0520]: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines) (2026), p. 1, 9, 11, 15, 16
