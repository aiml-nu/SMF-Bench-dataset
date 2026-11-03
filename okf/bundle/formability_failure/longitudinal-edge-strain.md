---
type: Phenomenon
title: longitudinal edge strain
description: Longitudinal strain at the flange edge in roll forming, arising because the edge travels a longer path than the centre-line, and linked to bow, twist and camber defects.
tags:
- roll forming
- edge strain
- flange
- longitudinal strain
- springback defects
- bow twist camber
sources:
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
In roll forming, the flange edge travels a larger distance than the centre-line material, which produces longitudinal strain at the flange edge [^R0513]. The level and distribution of this longitudinal edge strain are a prominent factor in common roll forming defects such as longitudinal bow, twist and camber [^R0513]. Peak edge strain is measured near the strip edge on the top surface just before the strip passes the roll centre [^R0513].

# Key facts

### Defect link
- Level and distribution of longitudinal edge strain are a prominent factor in longitudinal bow, twist and camber [^R0513].

### Influencing factors
- Peak longitudinal edge strain increases with material yield strength for DP600, DP1000 and MS900 in this study, contrary to some earlier numerical studies [^R0513]. The notes thus record a disagreement with earlier numerical work on yield strength.
- Peak longitudinal edge strain increases with material thickness, consistent with bending strain increasing with thickness [^R0513].
- Peak longitudinal edge strain decreases with increasing flange length and increases with forming angle [^R0513].
- Peak longitudinal edge strain was not significantly affected by inter-station distance, because the inter-station distance exceeded the theoretical deformation length for most experiments [^R0513].

### Measurement
- Peak edge strain was measured with single-element electrical resistance strain gauges (120 ohm, capable of up to 3% strain) on the top surface near the strip edge, just before the strip passes the roll centre [^R0513].

# Equations
- $\varepsilon_b = \frac{t}{2R}$ gives the bending strain at the edge [^R0513], where $\varepsilon_b$ is the bending strain, $t$ is the material thickness and $R$ is the radius of curvature of the neutral plane. Bending strain rises with thickness and falls with larger radius [^R0513].

# Practical guidance
- No explicit recommendations are given in the notes beyond the influence trends above [^R0513].

# Related concepts

- [material thickness](/process_design_simulation/material-thickness.md)
- [flange length](/process_design_simulation/flange-length.md)
- [forming angle](/process_design_simulation/forming-angle.md)
- [yield strength](/plasticity/yield-strength.md)
- [longitudinal bow](/quality_defects/longitudinal-bow.md)

[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 2, 4, 5, 6, 7, 11
