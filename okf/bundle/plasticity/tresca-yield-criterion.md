---
type: Model
title: tresca yield criterion
description: 'Tresca yield criterion: plastic yielding begins when the maximum shear stress reaches a critical value, equivalently when the largest minus smallest principal stress equals the flow stress.'
tags:
- yield criterion
- tresca
- maximum shear stress
- yield locus
- plasticity
- sheet metal
aliases:
- Tresca yield criterion
- maximum shear stress criterion
- tresca criterion
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0037
  resource: /references/R0037.md
  title: Yield Surface (Metal Plasticity - Lesson 2)
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0125
  resource: /references/R0125.md
  title: 'Plasticity and Deformation Process (Week 5: Yielding)'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0351
  resource: /references/R0351.md
  title: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0564
  resource: /references/R0564.md
  title: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Tresca yield criterion is an isotropic yield criterion stating that plastic flow starts when the maximum shear stress reaches a critical value, the shear yield stress K. It depends only on the largest and smallest principal stresses and is independent of the intermediate principal stress. In principal stress space its yield surface is a hexagonal prism with sharp corners that lies inside the von Mises cylinder.[^R0031][^R0037][^R0032][^R0412]

# Key facts

### Criterion and threshold
- Yielding occurs when the maximum shear stress reaches a critical value; with sigma1 >= sigma2 >= sigma3 this is sigma1 - sigma3 = sigma_f.[^R0412][^R0043]
- The criterion depends only on the largest shear stress in the body.[^R0036]
- The effective stress is the difference between the largest and smallest principal stresses.[^R0077]
- The criterion uses a single material constant, the yield shear stress.[^R0100][^R0077]
- Tresca's criterion is independent of the intermediate principal stress sigma2.[^R0031][^R0128]
- Hydrostatic pressure is considered insignificant in the criterion.[^R0043]
- Ductile yielding is attributed mainly to slip along oblique surfaces driven by shear stress.[^R0125]
- The criterion was published by Tresca in 1864 after experiments on metal extrusion, and was later refined by Guest.[^R0036][^R0038]
- Tresca proposed yielding at a critical maximum shear stress, a shift from earlier normal-stress-based ideas.[^R0100]

### Yield surface geometry
- In the principal stress plane the yield locus is an irregular hexagon whose vertices touch the von Mises ellipse at stress ratio alpha equal to zero, one, or infinity.[^R0038][^R0412]
- In three-dimensional principal stress space the surface is a hexagonal cylinder aligned with the hydrostatic axis, inscribed in the circular von Mises cylinder.[^R0038][^R0567]
- The pi-plane projection is a hexagon whose size depends on the uniaxial yield stress, circumscribed by the von Mises circle.[^R0043]
- The Tresca criterion gives maximum shear stress at Lode angle theta = 0 or pi/3 and minimum shear at theta = pi/6.[^R0077]
- The two predictions differ by at most about 15 percent for a given stress path.[^R0412]

### Comparison with von Mises
- The Tresca hexagon lies inside the von Mises ellipse, so Tresca predicts yielding at lower or equal stresses than von Mises for the same state.[^R0038][^R0043]
- Compared with von Mises, the criterion considers only the maximum shear stress and gives less accurate predictions under multiaxial loading.[^R0100]
- The Tresca surface has sharp corners, which makes it less convenient in numerical models than von Mises.[^R0032]
- Tresca is simpler than von Mises but ignores the intermediate principal stress.[^R0128]
- With a non-associated flow rule, von Mises stress is applied to the Tresca criterion for better numerical performance.[^R0077]

### Uniaxial and pure shear relations
- For pure shear, k is related to the uniaxial flow stress by sigma_f = 2k, so k = sigma_f/2.[^R0412][^R0317]
- In uniaxial tension with yield stress Y, k = Y/2 and sigma1 - sigma3 = Y.[^R0036]
- In a uniaxial tensile test the maximum shear stress at yield equals half the yield stress.[^R0125][^R0128]

### Plane stress conditions
- With sigma2 positive, yield occurs when sigma1 equals the yield stress; with sigma2 negative, when sigma1 minus sigma2 equals the yield stress.[^R0403]
- With principal stresses of the same sign, yield occurs when the larger absolute principal stress exceeds the yield stress; with opposite signs, when sigma_a minus sigma_b exceeds sigma_Y.[^R0125]
- In plane stress the locus is a hexagon in principal stress space as the stress ratio changes.[^R0559]

### Application notes from specific analyses
- In a deep drawing flange the Tresca relation is sigma_theta minus sigma_r = minus sigma_f0; the edge is in uniaxial compression, mid-flange gives no thickness change, and the die corner thins.[^R0412]
- For the spherical shell stress state the Tresca criterion was used to derive yield pressure.[^R0351]
- In upsetting, the difference between radial and axial stress equals the yield value Y during plastic flow.[^R0485]

# Equations
- Tresca yield condition: $\frac{1}{2}(\sigma_1-\sigma_3)=K$, where $\sigma_1$ and $\sigma_3$ are the maximum and minimum principal stresses and $K$ is the shear yield stress.[^R0031]
- Equivalent stress: $\sigma_0=\max(\sigma_1,\sigma_2,\sigma_3)-\min(\sigma_1,\sigma_2,\sigma_3)$, where $\sigma_0$ is the equivalent uniaxial yield stress.[^R0032]
- Maximum shear stress: $\tau_{max}=\frac{\sigma_1-\sigma_3}{2}=k$, with $k$ the shear yield stress.[^R0036][^R0317]
- Yield condition with flow stress: $|\sigma_{max}-\sigma_{min}|=\sigma_f$, where $\sigma_f$ is the current flow stress.[^R0559][^R0567]
- Uniaxial relation: $\sigma_1-\sigma_3=2k=\sigma_f$, where $\sigma_f$ is the uniaxial yield stress.[^R0412][^R0077]
- Maximum shear at yield: $\tau_{max}=\frac{\sigma_y}{2}$, where $\sigma_y$ is the uniaxial yield strength.[^R0061][^R0100]
- Two-dimensional condition: $|\sigma_1-\sigma_2|\leq\sigma_y$.[^R0061]

# Practical guidance
- Use the Tresca criterion only with a single shear yield constant, and treat it as conservative relative to von Mises, since it predicts yielding at or below von Mises loads.[^R0043][^R0038]
- For numerical models with sharp hexagonal corners, consider using von Mises stress in combination with a non-associated flow rule.[^R0032][^R0077]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [yield stress](/plasticity/yield-stress.md)
- [principal stress](/plasticity/principal-stress.md)
- [flow stress](/plasticity/flow-stress.md)
- [yield locus](/plasticity/yield-locus.md)
- [shear yield stress](/plasticity/shear-yield-stress.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [hosford yield function](/plasticity/hosford-yield-function.md)
- [yield strength](/plasticity/yield-strength.md)
- [failure criterion](/formability_failure/failure-criterion.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 1
[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 6
[^R0036]: Lecture 4 - Yield Criteria (), p. 2, 3
[^R0037]: Yield Surface (Metal Plasticity - Lesson 2) (2019), p. 4
[^R0038]: Slides on Yield Criteria (2018), p. 15, 16
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 23, 24
[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 7
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 284, 285, 364, 484
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 96, 97, 98, 99
[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 9, 10
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 41
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 83, 84
[^R0351]: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts (2025), p. 4
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 182, 190
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 52, 53, 60, 226, 227, 228
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 12
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2, 3
