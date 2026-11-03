---
type: Defect
title: warping
description: Warping is out-of-plane distortion of a section or panel, arising from torsion of asymmetric profiles, uneven material movement, or offset between load axis and shear centre.
tags:
- warping
- torsion
- shear centre
- sheet metal
- springback
- bending
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0202
  resource: /references/R0202.md
  title: How to Use an English Wheel and Bead Roller - Sheet Metal Fabrication
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Warping is the out-of-plane deformation of a cross-section under torsion, which produces axial stresses when torsion is non-uniform. In forming, the term also covers unwanted waviness or distortion of flat panels caused by uneven material movement. For asymmetric profiles during bending, it is torsional distortion caused by an offset between the force application axis and the shear centre [^R0077][^R0550][^R0202].

# Key facts

### Torsional warping analysis
- The warping constant is the integral of the squared warping function over the cross-section area and is used in analysing non-uniform torsion [^R0077].
- The axial stress from non-uniform torsion is proportional to the bimoment divided by the warping constant; the warping modulus is the warping constant divided by the maximum warping function value [^R0077].
- The COMSOL beam interface does not use warping properties because it assumes pure St Venant torsion, although warping data can be used for manual estimates [^R0077].

### Warping in bending of asymmetric profiles
- Warping arises when the force application axis is offset from the shear centre of an asymmetric cross-section, inducing torsion moments [^R0550].
- In three-roll push-bending of L-profiles, partial cross-sectional heating reduced warping by up to 76% and springback by up to 44% as the temperature of the heated area increased [^R0550].
- The warping reduction from local heating is attributed to a shift of the stress-free fibre caused by the temperature gradient, which moves the shear centre and gives a quasi-symmetric bending case [^R0550].

### Warping of flat panels
- Running a panel through a bead roller without pre-treatment causes warp in the flat panel, seen as waviness after the beads are rolled [^R0202].

# Equations
- $C_w=\int_A \omega^2\,dA$ : warping constant, where $\omega$ is the warping function and $A$ the cross-section area [^R0077].
- $\sigma_w=\frac{B\,\omega}{C_w}$ : axial stress from non-uniform torsion, where $B$ is the bimoment, $\omega$ the warping function and $C_w$ the warping constant [^R0077].

# Practical guidance
- Local heating of the cross-section during three-roll push-bending of L-profiles can reduce warping and springback, with the effect increasing with temperature of the heated area [^R0550].
- Pre-treating a flat panel before bead rolling is implied as a means to avoid warp, since running a panel without pre-treatment causes waviness [^R0202].

# Related concepts

- [torsion](/process_design_simulation/torsion.md)
- [beam cross section properties](/process_design_simulation/beam-cross-section-properties.md)
- [oil canning](/quality_defects/oil-canning.md)
- [bead rolling](/tooling_equipment/bead-rolling.md)
- [springback](/springback_residual/springback.md)
- [local heating](/springback_residual/local-heating.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 781, 782
[^R0202]: How to Use an English Wheel and Bead Roller - Sheet Metal Fabrication (), p. 1, 2
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 113, 122
