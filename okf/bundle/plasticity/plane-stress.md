---
type: Model
title: plane stress
description: Two-dimensional stress state in a thin body in which all stress components normal to the plane (out-of-plane) are taken as zero, so only in-plane stresses act.
tags:
- plane stress
- elasticity
- sheet metal
- membrane stress
- 2d idealisation
- thin plate
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0119
  resource: /references/R0119.md
  title: Two-Dimensional Formulation (plane strain/plane stress)
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
- id: R0123
  resource: /references/R0123.md
  title: Plane Stress and Strain
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0125
  resource: /references/R0125.md
  title: 'Plasticity and Deformation Process (Week 5: Yielding)'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0129
  resource: /references/R0129.md
  title: What Is the Difference Between Plane Stress and Plane Strain?
- id: R0130
  resource: /references/R0130.md
  title: 'Unit 6: Plane Stress and Plane Strain (16.20 Structural Mechanics)'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0561
  resource: /references/R0561.md
  title: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane stress is a two-dimensional idealisation for thin bodies, such as plates and sheets, in which the stress components normal to the midplane (out-of-plane) are taken as zero, so only in-plane normal and shear stresses remain [^R0124][^R0130][^R0119]. It holds exactly on the two free faces and is an approximation in the interior, improving as thickness decreases [^R0129]. In sheet forming it is the standard assumption, with the through-thickness stress set to zero and deformation described by membrane stresses [^R0412][^R0403].

# Key facts

### Definition and assumptions
- Plane stress applies to structures thin in the out-of-plane direction, where loads and stresses lie in a 2-D plane [^R0077][^R0123][^R0317].
- The out-of-plane stresses sigma_zz, sigma_yz and sigma_xz are assumed zero, and displacement does not vary through the thickness [^R0130][^R0119].
- Loads act in the midplane and are symmetric about it; in-plane stresses and strains are uniform through the thickness; transverse normal and shear stresses are zero or negligible [^R0121].
- Plane stress and plane strain are limit-case idealisations rarely met rigorously; the choice is a matter of engineering judgement [^R0123].
- Relaxing the zero transverse-stress assumption gives a generalised plane stress state; precluding transverse strains gives plane strain [^R0121].
- Plane strain is relevant for a 2-D cut through an object long in the out-of-plane direction [^R0077][^R0123].
- A free surface always has a local plane stress state [^R0129].
- By definition, all stress components other than those in the xy plane are zero and contribute no internal work [^R0118].

### Geometric limits
- Plane stress is generally used when thickness is very small compared with other dimensions, typically less than 1/10 of length and width [^R0124].
- Thickness should typically be 10% or less of the shortest in-plane dimension, and thickness should change gradually [^R0121].
- Sudden thickness changes may cause stress concentrations [^R0121].
- Plane stress as formulated applies to transversely homogeneous (monocoque) plates; composite and honeycomb sandwich plates are excluded because they require coupled bending and stretching treatment [^R0121].
- Thick plates of 5 to 6 mm should not be treated as plane stress for sheet forming [^R0412].

### Accuracy and examples
- For a thin plate with a hole under tension, transverse stress is negligible and plane stress is good; for thicker plates the transverse stress reaches about 0.8 MPa against a 1 MPa applied load [^R0129].
- A thin-walled pressure vessel is in plane stress because radial stress is negligible compared with hoop stress when radius over thickness is much greater than one [^R0123][^R0128].
- Thin pressure-vessel skins, such as aircraft fuselage skins under about 70 kPa internal pressure, behave in plane stress [^R0130].
- Typical examples include thin metal or plastic sheets, car body parts, thin composite laminates, a thin plate with a central hole, and a circular plate under edge loading [^R0124][^R0119].
- Plane stress yield functions are adequate when thickness-direction stress is negligible but lose accuracy when it is significant [^R0045].

### Strain behaviour
- Plane stress does not constrain out-of-plane expansion or contraction [^R0124].
- The out-of-plane strain is nonzero and is obtained from the in-plane strains through Poisson's ratio [^R0125][^R0123][^R0129].
- In a laterally constrained sheet the thickness strain is nonzero due to the Poisson effect [^R0123].
- In plane stress all three strains exist and are related by volume constancy [^R0412].
- In sheet forming an in-plane stretch with width contraction can produce a slight thickness increase, unlike the expected thinning [^R0412].

### Sheet forming
- Sheet forming is treated as plane stress: the through-thickness normal stress is zero because contact pressure is below the yield strength [^R0412][^R0559].
- Contact pressure between sheet and tooling is generally much lower than yield stress [^R0559].
- Plane stress is usually acceptable because contact pressure is small relative to sheet flow stress, except at very small tool radii [^R0561].
- Most sheet forming processes are in plane stress, with in-plane stresses called membrane stresses [^R0403].
- Cases where through-thickness stress cannot be neglected require a three-dimensional yield theory [^R0559].

### Computational treatment
- In COMSOL plane stress is enforced by solving for out-of-plane strains with extra degrees of freedom rather than by a modified constitutive relation [^R0077].
- Isotropic and orthotropic materials need one extra degree of freedom; anisotropic materials need three [^R0077].
- The limit analysis thesis uses two-dimensional solids in plane stress with linear triangular elements [^R0051].
- The essential work of fracture method requires the ligament to be in a plane stress state [^R0056].

# Equations
- Plane stress elasticity matrix: $D=\frac{E}{1-\nu^2}\begin{bmatrix}1&\nu&0\\ \nu&1&0\\ 0&0&\frac{1-\nu}{2}\end{bmatrix}$, where $E$ is the elastic modulus and $\nu$ is Poisson's ratio [^R0118].
- In-plane stresses: $\sigma_x=\frac{E(\varepsilon_x+\nu\varepsilon_y)}{1-\nu^2}$ and $\sigma_y=\frac{E(\varepsilon_y+\nu\varepsilon_x)}{1-\nu^2}$ [^R0125].
- Normal strains: $\varepsilon_{xx}=\frac{1}{E}(\sigma_{xx}-\nu\sigma_{yy})$, $\varepsilon_{yy}=\frac{1}{E}(\sigma_{yy}-\nu\sigma_{xx})$, $\varepsilon_{zz}=-\frac{\nu}{E}(\sigma_{xx}+\sigma_{yy})$, with $\sigma_{zz}=0$ [^R0123].
- Through-thickness strain: $\varepsilon_z=-\frac{\nu}{1-\nu}(\varepsilon_x+\varepsilon_y)$, where $\varepsilon_x,\varepsilon_y$ are in-plane strains [^R0125].
- Plane stress assumptions: $\sigma_{zz}=0$, $\sigma_{yz}=0$, $\sigma_{xz}=0$, $\partial/\partial z=0$ [^R0130].
- In-plane equilibrium: $\frac{\partial \sigma_{\beta\alpha}}{\partial y_\beta}+f_\alpha=0$, where $\sigma$ is stress, $y$ is coordinate, $f$ is body force per unit volume, and indices run over the in-plane directions 1 and 2 [^R0130].
- Thin-walled cylinder: $\sigma_\theta=Pr/t$, $\sigma_z=Pr/2t$, $\sigma_r\approx 0$, where $P$ is internal pressure, $r$ mean radius and $t$ wall thickness [^R0128].

# Practical guidance
- Use plane stress when thickness is small, typically below 1/10 of the in-plane dimensions and varying gradually, and loads lie in the plane [^R0124][^R0121].
- Check the assumption a posteriori: compare transverse stress with applied load, as thicker plates may show significant transverse stress [^R0129].
- For sheet forming, use plane stress for sheets, not thick plates of 5 to 6 mm [^R0412].

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [stress ratio](/plasticity/stress-ratio.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [linear elastic material](/plasticity/linear-elastic-material.md)
- [hooke's law](/plasticity/hooke-s-law.md)
- [principal stress](/plasticity/principal-stress.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [yield function](/plasticity/yield-function.md)
- [thickness stress](/plasticity/thickness-stress.md)
- [essential work of fracture](/testing_characterisation/essential-work-of-fracture.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 2
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 6, 10
[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 3
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 227, 423, 424
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 1, 4
[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 11, 16, 17
[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 3, 4, 5
[^R0123]: Plane Stress and Strain (), p. 1, 2, 4
[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 1, 3, 5
[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 31
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 19
[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 4, 6, 7, 8, 9
[^R0130]: Unit 6: Plane Stress and Plane Strain (16.20 Structural Mechanics) (2002), p. 2, 3, 4, 15
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 68
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 179
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 37, 42, 75, 78
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 4
[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 6
