---
type: Model
title: forming force prediction in single point incremental forming
description: Empirical and analytical models for tool forces in SPIF of cones, depending on material strength, sheet thickness, tool diameter and scallop height.
tags: []
sources:
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical and analytical models for tool forces in SPIF of cones, depending on material strength, sheet thickness, tool diameter and scallop height.

# Key facts

- Steady-state axial force in SPIF of cones increases with material tensile strength, sheet thickness and tool diameter, and decreases with scallop height and wall angle according to the Aerens regression model.[^R0447]
- Upper bound theory has been used for preliminary force prediction of truncated cones, but needs empirical coefficients to combine deformation modes.[^R0447]
- Predicted vertical forces are often higher than measured forces and show large scatter; force prediction is sensitive to element stiffness, contact penalty coefficient, friction, and blank sliding.[^R0447]

# Equations

- $F_{z,s}=0.0716\,R_m\,t^{1.57}\,d_t^{0.41}\,\Delta h^{0.09}\,\alpha\cos\alpha$ — Axial steady-state force in newtons from Aerens et al.; R_m is tensile strength (N/mm2), t sheet thickness (mm), d_t tool diameter (mm), Δh scallop height (mm), α wall angle (degree).[^R0447]
- $\Delta h=\frac{\Delta Z^2}{4\sin\alpha\,\tan\alpha}\cdot\frac{1}{d_t}$ — Scallop height from depth increment ΔZ, wall angle α and tool diameter d_t (as printed in the source, with extraction ambiguity).[^R0447]

# Related concepts

- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [scallop height](/quality_defects/scallop-height.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)

[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 16, 17, 18
