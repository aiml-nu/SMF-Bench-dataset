---
type: Test Method
title: hole expansion test
description: Test that expands a punched or pre-drilled sheet hole with a conical punch until edge cracking, used to measure edge stretchability (hole expansion ratio).
tags:
- hole expansion
- stretch flangeability
- edge cracking
- ISO 16630
- formability test
- sheet metal
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hole expansion test expands a punched or pre-drilled hole in sheet with a conical punch until a crack appears at the hole edge. The hole edge is in uniaxial circumferential tension, so edge cracking limits the formability of the hole[^R0412]. It is used to rank edge stretchability and flangeability of a sheet grade with a given edge condition[^R0510][^R0055].

# Key facts

### Standards and set-up
- ISO 16630 is the primary standard for the test, and JIS Z 2256 is based on it with only minor differences, if any[^R0510].
- The standard specifies a 10 mm starting hole punched with 12% clearance, clamped and expanded by a 60 degree conical punch[^R0510].
- A 60 degree conical punch, punch velocity 1.0 mm/s and degreased specimens are used in one described procedure[^R0055].
- In a DP800 study, 200 mm diameter blanks of 1.2 mm thickness with a 10 mm hole at 12% punching clearance were expanded until a crack was detected visually[^R0509].
- A 5 mm high drawbead clamps the blank before punch movement; blank holder force was about 330 kN rising to about 380 kN in that experiment[^R0509].
- In a DP980 benchmark the initial hole diameter was 30 mm, with friction coefficient 0.1 between blank and punch and 0.15 for other contacts[^R0048].

### Termination and crack onset
- The test stops when a through-thickness crack is observed or when the load drops by more than a critical threshold[^R0510].
- The test is commonly terminated at a visible through-thickness crack, while DIC-based studies recommended determining the hole expansion ratio at the onset of edge crack on the outer radius[^R0509].
- A punched specimen is penetrated until a through crack appears at the hole edge[^R0055].

### Mechanics
- Tangential tensile stresses develop at the hole edge, and cracks initiate on the side of the sheet away from the punch[^R0055].
- Strains at the expanding hole edge follow a uniaxial strain path until the fracture limit is reached[^R0448].
- Removing burr and cold-worked metal from the punched edge increases hole expansion considerably[^R0327].
- Hole expansion rises with strain hardening exponent n and r-bar and falls with tensile strength[^R0327].
- Experimental fracture in a DP980 benchmark occurred about 8 mm from the hole edge in the rolling direction at a punch stroke of 19.75 ± 0.25 mm; a non-associated yld2004-18p model predicted about 6 mm[^R0048].
- Material inflow from the draw bead suppresses thinning in experiment, so FE thinning is generally larger than measured and strain distribution shapes are compared rather than absolute values[^R0048].
- Hole expansion tests were used with central hole tension tests to calibrate an edge fracture model for DP780 trimmed edges[^R0297].

### Reproducibility and limitations
- Results are highly sensitive to specimen preparation, test parameters and operator subjectivity[^R0510].
- One European study reported an unacceptably large difference between laboratories and concluded the method was not useful in practice[^R0510].
- Edge-preparation-dependent local formability tests may show limited reproducibility between labs, whereas true fracture strain, reduction in area and thickness strain at fracture from a tensile test are typically repeatable[^R0448].
- Results from different test conditions should be compared with caution because the standards restrict sample preparation and test variables that do not reflect production conditions[^R0510].

# Equations
- $HER(\%) = \frac{D_f - D_0}{D_0}\times 100$, hole expansion ratio, where $D_0$ is the original hole diameter and $D_f$ the final hole diameter at edge crack[^R0327].
- $HE\% = \frac{D_f - D_0}{D_0}\times 100$, hole expansion percentage, where $D_0$ is the initial hole diameter and $D_f$ the final diameter at edge crack[^R0412].

# Practical guidance
- Compare hole expansion results only under identical standard conditions, since production conditions are not reflected by the standard sample preparation[^R0510].
- Remove burr and cold-worked metal from the punched edge to increase hole expansion[^R0327].

# Related concepts

- [edge fracture](/quality_defects/edge-fracture.md)
- [formability](/formability_failure/formability.md)
- [hole expansion ratio](/formability_failure/hole-expansion-ratio.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [fracture](/formability_failure/fracture.md)
- [thickness strain](/formability_failure/thickness-strain.md)
- [anisotropy](/plasticity/anisotropy.md)
- [stress limit curve](/formability_failure/stress-limit-curve.md)
- [fractography](/testing_characterisation/fractography.md)
- [stretch flangeability](/formability_failure/stretch-flangeability.md)
- [burr](/quality_defects/burr.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 10, 11, 13
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 89, 90
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 9, 16
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 58
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 161, 162, 257
[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 4
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 3, 6, 10
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 1, 2
