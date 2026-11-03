---
type: Model
title: beam cross section properties
description: Geometric section properties of a beam cross section (area, centroid, principal inertia, radius of gyration) computed from a 2D sketch for use in beam models.
tags:
- beam
- cross section
- moment of inertia
- principal axes
- section properties
- 2d analysis
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Beam cross section properties are geometric quantities such as area, centroid, principal moments of inertia, shear and torsion constants and warping constant. They are used as input to beam models and can be derived from a 2D cross-section sketch. Values may come from tables, handbook formulas, built-in common sections, or a 2D cross-section computation [^R0077].

# Key facts

### Sources of section data
- Section properties such as area and moments of inertia can be obtained from tabulated values, handbook formulas, built-in common sections, or a 2D cross section computation [^R0077].
- For non-standard shapes the 2D computation is the only realistic option [^R0077].
- 2D computation is more accurate than handbook approaches because it does not rely on common engineering approximations such as thin-walled assumptions or neglecting fillets [^R0077].

### Limitations for stress use
- The beam interface computes stresses only approximately from section properties, assuming all stresses interact in the worst possible way [^R0077].
- When beam stresses exceed allowable values, detailed stresses from the true cross-section geometry may be needed [^R0077].

### Computation
- The area is the integral of the cross-section domain and the centroid is the area-weighted average of the coordinates [^R0077].
- Principal moments of inertia follow from Mohr's circle of the second moments Ixx, Iyy and Ixy [^R0077].
- The angle to the principal axis is computed with atan2 so that it is correct for all rotations, returning values in the interval -pi to pi [^R0077].

# Equations
- Principal moments of inertia: $I_{1,2}=\frac{I_{xx}+I_{yy}}{2}\pm R$, with $R=\sqrt{\left(\frac{I_{xx}-I_{yy}}{2}\right)^2+I_{xy}^2}$, where $I_{xx}, I_{yy}, I_{xy}$ are second moments about the centroid and $R$ is the Mohr circle radius [^R0077].
- Principal axis rotation: $\alpha=\frac{1}{2}\operatorname{atan}\left(\frac{-2I_{xy}}{I_{xx}-I_{yy}}\right)$, the rotation from the x-axis to the first (largest) principal axis [^R0077].
- Radius of gyration: $r_g=\sqrt{\frac{I_1+I_2}{A}}$, where $A$ is the cross-section area and $I_1, I_2$ are the principal moments of inertia [^R0077].

# Related concepts

- [shear correction factor](/process_design_simulation/shear-correction-factor.md)
- [torsion](/process_design_simulation/torsion.md)
- [warping](/process_design_simulation/warping.md)
- [von mises effective stress](/process_design_simulation/von-mises-effective-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 762, 763, 768, 769
