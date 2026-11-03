---
type: Phenomenon
title: plane strain
description: Two-dimensional strain state in which strain normal to the analysis plane (or along one axis) is zero, typical of long or thick bodies and of sheet forming with zero minor strain.
tags:
- plane strain
- 2D elasticity
- sheet metal
- forming limit
- stress state
- constitutive
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0071
  resource: /references/R0071.md
  title: Strain Transformation equations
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
- id: R0122
  resource: /references/R0122.md
  title: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw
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
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0135
  resource: /references/R0135.md
  title: 'Plane-Strain Slip-Line Fields For Metal-Deformation Processes: A Source Book and Bibliography (preview)'
- id: R0136
  resource: /references/R0136.md
  title: The theory of plane plastic strain for anisotropic metals
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0420
  resource: /references/R0420.md
  title: 'Hyperplasticity: Increased forming limits at high workpiece velocity'
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane strain is a two-dimensional idealisation in which the normal and shear strains involving one axis (z) are zero, so deformation occurs only in the xy plane. It applies to long prismatic or thick bodies with loads independent of the long axis, and in sheet forming it is the zero-minor-strain state. The out-of-plane stress is nonzero even though its strain is zero.[^R0071][^R0130][^R0123]

# Key facts

### Definition and applicability
- Plane strain holds when epsilon_z = 0, gamma_xz = 0 and gamma_yz = 0.[^R0071]
- It applies to structures that are very long or thick in one direction, where deformation along that axis is assumed to be zero.[^R0124]
- It applies to long prismatic bodies where the length along z is much larger than the x and y dimensions, with loads in the x-y plane not changing with z.[^R0130][^R0119]
- Physical constraints or symmetry that prevent out-of-plane strain produce plane strain, and the body behaves uniformly along the long direction.[^R0124]
- Plane strain is the only 2D solid mechanics formulation without approximations; it applies when the object is constrained in z between two rigid walls with roller-type boundary conditions.[^R0129]
- A long object with free ends is not necessarily in plane strain; plane strain holds only when the ends are fixed, and a long free object is better described by generalized plane strain away from the ends.[^R0129]
- Typical examples include long tunnels, buried pipelines, earth dams, cross-sections of extrusion dies, dams under water pressure and solid propellant rockets under high internal pressure.[^R0124][^R0130]
- Holes, notches or sharp corners can make the local stress three-dimensional even when the rest of the structure is modeled in 2D.[^R0124]
- When uncertain between plane stress and plane strain, running both models gives lower and upper bounds on stress or strain; a full 3D model gives higher accuracy.[^R0124]

### Stresses and fields
- In plane strain the out-of-plane stress is nonzero while the out-of-plane strain is zero, the opposite of plane stress.[^R0123][^R0118]
- Plane strain sigma_z is nonzero although no load acts along z, so it is eliminated from the equations using the z-direction stress-strain relation.[^R0130]
- The out-of-plane stress can be found from the in-plane stresses after solving.[^R0119]
- Plane strain and plane stress give identical equilibrium equations and boundary conditions; only the elastic-constant coefficients in Navier's and compatibility equations differ.[^R0119]
- The plane stress transformation equations can be applied to plane strain because sigma_z does not appear in the in-plane equilibrium equations.[^R0071]
- The stress perpendicular to the xy plane contributes no internal work and can be evaluated afterwards from the in-plane stresses.[^R0118]
- For thermal expansion with in-plane free expansion, plane strain inhibits out-of-plane expansion and builds a strong compressive transverse stress across the whole section.[^R0129]
- In the thermal example with temperature proportional to x*y (max 100 K), plane strain gave transverse stress ranging from -245 to 0 MPa for steel.[^R0129]
- In fracture mechanics plane strain is commonly used near the crack tip because the singular strain state there is strongly constrained in the thickness direction, although it underestimates global deformation in the plate.[^R0129]

### Mapping to plane stress
- For isotropic materials, plane stress and plane strain problems can be mapped into each other through a fictitious-property technique, allowing a plane stress program to solve plane strain problems.[^R0121]
- Plane strain can be obtained from the plane stress constitutive matrix by substituting a fictitious modulus and Poisson ratio.[^R0121]
- Plane strain analyses can be applied to a wider range of problems than might be expected, similar to plane stress.[^R0123]

### Sheet metal forming and forming limits
- In plane strain the minor strain is zero and the major strain is positive, which corresponds to the minimum of the forming limit curve.[^R0151][^R0455]
- Plane strain is located at the origin of the minor-strain axis on the forming limit diagram, and the limit curve has its minimum there.[^R0151]
- The plane strain strain ratio is zero and the stress ratio is one half.[^R0576][^R0560]
- FLC0 expresses formability in plane strain and is the value at which crack formation usually occurs in cold forming.[^R0059]
- Sheet metals are most susceptible to failure under plane strain conditions, and sheet in plane strain is particularly liable to splitting failure.[^R0360][^R0560]
- A change of strain path toward plane strain sharply reduces formability; uniaxial or biaxial prestrain followed by plane strain greatly reduces the forming limit strains.[^R0285]
- A change to plane strain is more detrimental after primary balanced biaxial stretching than after primary uniaxial tension.[^R0285]
- Plane strain occurs in channel side walls or cup wall regions.[^R0132]
- Under plane strain the yield locus point is located slightly off the axis in the stress plane, at alpha = 1/2.[^R0132]
- Plane strain forming limit improved more than two times at high strain rate for aluminum, copper and IF iron.[^R0420]
- Plane strain produced the smallest martensite transformation among tension, plane strain and biaxial tension modes.[^R0289]
- The alternative specimen method has limitations in mapping the plane-strain region because crack localisation there depends strongly on boundary conditions.[^R0293]
- Single point incremental forming of a rotational symmetric truncated cone is assumed to occur under plane strain conditions, with circumferential strain zero, which is supported by experiments.[^R0445]
- Plane strain membrane codes predict strains accurately without tooling curvature but lose accuracy when bending strains become significant.[^R0360]
- Plane-strain metal deformation is the category most intensively exploited with slip-line field theory for metal processing.[^R0135]
- Axisymmetric and plane-strain symmetry assumptions have very similar formulation and execution time and can greatly reduce model size.[^R0578]

### Plasticity
- For plane strain of isotropic metals the equations are hyperbolic, with characteristics along directions of maximum shear stress or shear strain-rate.[^R0136]
- In plane plastic strain the z axis is normal to the planes of flow, and the stress normal to those planes is set by the in-plane stresses and the anisotropy parameters.[^R0136]
- Under plane strain the zero-extension direction is perpendicular to the major principal stress.[^R0412]
- In the channel draw, samples were stretched in the transverse direction only, with rolling direction strain near zero and thickness strain negative.[^R0122]

# Equations
- Out-of-plane strain condition: $\varepsilon_z = 0$, $\varepsilon_{13}=\varepsilon_{23}=\varepsilon_{33}=0$ where $\varepsilon_z$ is the out-of-plane normal strain.[^R0129][^R0130]
- Out-of-plane stress: $\sigma_z=\nu(\sigma_x+\sigma_y)$ where $\sigma_z$ is the out-of-plane stress, $\sigma_x,\sigma_y$ the in-plane stresses and $\nu$ Poisson's ratio.[^R0125][^R0123][^R0119]
- With initial strain: $\sigma_z=\nu(\sigma_x+\sigma_y)-E\varepsilon_{z0}$ where $E$ is the elastic modulus and $\varepsilon_{z0}$ the initial strain.[^R0118]
- Fictitious Poisson ratio for mapping plane stress to plane strain: $\nu^{*}=\frac{\nu}{1-\nu}$ where $\nu^*$ is the fictitious Poisson ratio.[^R0121]
- Principal stresses in plane strain: $\sigma_1 = \frac{2}{\sqrt{3}}\sigma$ and $\sigma_2 = \frac{1}{2}\sigma_1$ where $\sigma$ is the effective stress.[^R0560]

# Practical guidance
- Run both plane stress and plane strain models when unsure, to bracket stress or strain; use a full 3D model for higher accuracy.[^R0124]
- Use plane strain near crack tips in fracture analysis, recognising it underestimates global plate deformation.[^R0129]
- Use plane strain only when ends are fixed; treat long free objects with generalized plane strain away from the ends.[^R0129]
- Be aware that plane strain membrane codes lose accuracy when bending strains are significant.[^R0360]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [hooke's law](/plasticity/hooke-s-law.md)
- [hookes law](/plasticity/hookes-law.md)
- [strain path](/formability_failure/strain-path.md)
- [strain transformation](/plasticity/strain-transformation.md)
- [thermal strain](/rate_temperature/thermal-strain.md)
- [airy stress function](/process_design_simulation/airy-stress-function.md)
- [navier equations](/plasticity/navier-equations.md)
- [beltrami-michell equation](/plasticity/beltrami-michell-equation.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 22
[^R0071]: Strain Transformation equations (), p. 2, 3
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 1, 4
[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 4, 5, 17, 18
[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 4, 12, 13
[^R0122]: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw (2014), p. 2
[^R0123]: Plane Stress and Strain (), p. 1, 6
[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 1, 4, 5
[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 32
[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 3, 4, 9, 13, 14, 15
[^R0130]: Unit 6: Plane Stress and Plane Strain (16.20 Structural Mechanics) (2002), p. 9, 10, 11, 12, 13, 16
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 8, 12
[^R0135]: Plane-Strain Slip-Line Fields For Metal-Deformation Processes: A Source Book and Bibliography (preview) (1982), p. 6
[^R0136]: The theory of plane plastic strain for anisotropic metals (1949), p. 1, 2
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 35, 37
[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 6
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 1, 6, 9
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 7
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 2
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 136
[^R0420]: Hyperplasticity: Increased forming limits at high workpiece velocity (1994), p. 2
[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 8
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 289, 295
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 11
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 37
