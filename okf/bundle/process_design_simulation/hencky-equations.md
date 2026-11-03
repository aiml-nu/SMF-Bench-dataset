---
type: Equation
title: hencky equations
description: Hencky equations are the stress relations of plane plastic flow that keep the mean stress and yield-contour arc length constant along the two slip-line families, generalizing the classical isotropic form.
tags:
- hencky equations
- slip lines
- plane plastic flow
- anisotropic yield
- mean stress
- sheet metal forming
sources:
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
- id: R0135
  resource: /references/R0135.md
  title: 'Plane-Strain Slip-Line Fields For Metal-Deformation Processes: A Source Book and Bibliography (preview)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hencky equations are equilibrium relations for plane plastic flow stating that the mean normal stress, combined with the arc length around the yield contour, is constant along each slip-line family. They generalize the classical Hencky equations to anisotropic yield contours obeying maximum plastic work [^R0117]. For isotropic materials they reduce to the constancy of sigma plus 2k times phi along slip lines [^R0117]. The equations are named after Hencky, who stated them in 1923, although Kotter had given them in a more general form in 1903 [^R0135].

# Key facts

### General anisotropic case
- For a general anisotropic yield contour obeying maximum plastic work, the mean in-plane normal stress minus the arc length around the yield contour is constant along alpha slip lines, and the sum is constant along beta slip lines [^R0117].
- The extension of Hencky's first theorem holds in the anisotropic case: the change in arc length between two lines of one family is the same for each intersecting line of the other family [^R0117].

### Isotropic case
- For an isotropic material the yield contour is a circle of radius k (shear yield stress), so the equations reduce to the constancy of sigma plus 2k times phi along slip lines [^R0117].

### Context
- Hencky's first and second theorems are presented in the basic theory of plane plastic flow [^R0135].

# Equations
- $\sigma - l = \text{constant along an } \alpha \text{ line}$, and $\sigma + l = \text{constant along a } \beta \text{ line}$ [^R0117]. Here $\sigma$ is the mean in-plane normal stress, $l$ is the arc length around the reduced yield contour in the Mohr plane measured from a reference point, and $\alpha$, $\beta$ are the two slip-line families [^R0117].
- Isotropic reduction: $\sigma + 2k\varphi = \text{constant}$ along slip lines, where $k$ is the shear yield stress and $\varphi$ is the slip-line direction angle [^R0117].

# Related concepts

- [slip line theory](/process_design_simulation/slip-line-theory.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [slip-line field theory](/process_design_simulation/slip-line-field-theory.md)
- [plane strain](/plasticity/plane-strain.md)

[^R0117]: Plane strain slip line theory for anisotropic rigid/plastic materials (1973), p. 4, 5
[^R0135]: Plane-Strain Slip-Line Fields For Metal-Deformation Processes: A Source Book and Bibliography (preview) (1982), p. 9, 15
