---
type: Model
title: von mises yield criterion
description: The von Mises yield criterion states that yielding occurs when the distortion (shear strain) energy, equivalently the second deviatoric stress invariant J2, reaches a critical value, and is widely used for ductile metals.
tags:
- von mises
- yield criterion
- j2 plasticity
- plane stress
- isotropic
- distortion energy
aliases:
- von Mises criterion
- von Mises yield criterion
- von mises criterion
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
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0102
  resource: /references/R0102.md
  title: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0125
  resource: /references/R0125.md
  title: 'Plasticity and Deformation Process (Week 5: Yielding)'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The von Mises criterion is an isotropic, pressure-insensitive yield criterion stating that plastic flow begins when the distortion (shear strain) energy per unit volume, equivalently the second deviatoric stress invariant J2, reaches a critical value [^R0031][^R0051][^R0043]. Yielding depends on all three principal stresses and not on hydrostatic stress [^R0031][^R0128][^R0077]. It is widely used for ductile metals [^R0061][^R0125].

# Key facts

### Physical basis and scope
- Yielding is based on the observation that hydrostatic pressure cannot cause yielding; yielding occurs at a critical distortional elastic energy [^R0043].
- Hydrostatic stress components do not affect yielding; yielding depends on deviatoric stress components [^R0128][^R0567].
- The criterion is independent of the first stress invariant, so plastic flow does not depend on mean pressure [^R0077][^R0317].
- For ideal plastic von Mises bodies, plastic volume change is zero [^R0051][^R0077].
- The criterion agrees well with experimental data for many ductile metals such as copper, nickel, aluminium, cold-worked mild steel, and medium carbon and alloy steels [^R0051]. Experimental data for mild steel and Cr-V steel agree well, whereas cast iron (brittle) agrees better with the maximum principal stress criterion [^R0125].
- It is not suitable for pressure-dependent materials such as soils, polymers, or composites, or for anisotropic materials such as rolled metals [^R0100].
- It was verified experimentally for polycrystalline isotropic metals, starting with tension-torsion tests of Taylor and Quinney [^R0102].
- It did not fit the biaxial data of one study because texture causes non-isostress behaviour [^R0106].
- It predicts better yield behaviour than Tresca for most polycrystalline metals, and its smooth surface suits numerical models [^R0032].

### Yield surface geometry
- In principal stress space the yield surface is a circular cylinder of infinite length whose axis is the hydrostatic axis [^R0100][^R0567][^R0038].
- In the deviatoric plane the locus is a circle of radius sqrt(2/3) sigma_y, circumscribing the Tresca hexagon [^R0412][^R0131][^R0552].
- In plane stress (sigma3 = 0) the yield locus is an ellipse with semi-major axis sqrt(2) sigma_f and semi-minor axis sqrt(2/3) sigma_f, a major-to-minor ratio of sqrt(3):1 [^R0412][^R0051][^R0133].
- The ellipse lies outside the Tresca hexagon [^R0133][^R0038].

### Calibration and shear ratio
- Calibrated from uniaxial tension, the criterion gives identical yield in tension and compression and needs only one yield test [^R0043][^R0100].
- The pure-shear yield stress is k = sigma_T / sqrt(3), about 0.577 of the uniaxial yield stress [^R0043][^R0047][^R0100].
- The von Mises criterion predicts pure-shear yielding about 16% higher than Tresca [^R0043].
- Both von Mises and Tresca are meant for isotropic materials and contain no plastic strain ratio R [^R0412][^R0559].
- Predicted stresses differ from Tresca by no more than about 15 percent in plane stress [^R0559].
- Under torsion, the von Mises prediction deviated from experiment by up to about 10 percent for MB1 and about 25 percent for MB2 [^R0040].
- The von Mises model overpredicts the radial yield stress by up to 25 percent for loading in the radial direction of an extruded bar [^R0040].
- The shear to tensile stress ratio of the criterion is 0.50 and measured ratios for four tested materials exceeded this value [^R0302].

### Equivalent stress and strain
- The von Mises equivalent (effective) stress is sqrt(3 J2) and yielding occurs when it equals the uniaxial yield stress [^R0077][^R0043][^R0555].
- Under plane strain the effective stress is sqrt(3)/2 times the major principal stress, a ratio of effective stress to maximum shear stress of sqrt(3); for uniaxial tension that ratio is 2 [^R0576].
- Under plane strain stretching the von Mises equivalent strain rate equals 2 d1 / sqrt(3) [^R0341].
- For balanced biaxial tension in plane stress, the equivalent stress equals the principal stress and the equivalent plastic strain equals twice the principal plastic strain [^R0106].
- The effective stress is the uniaxial stress lying on the yield surface at the same distance from the hydrostatic axis as the current stress state [^R0125].

### Disagreements and related notes
- In one reported biaxial tension case of mild steel, von Mises was slightly more conservative than Tresca and stayed below the 400 MPa yield limit [^R0061].
- With isotropic hardening, a single uniaxial tensile test characterises the yield surface and hardening [^R0299].
- Strain-hardening raises the cylinder radius as the element strains [^R0567].
- Von Mises with isotropic and combined hardening was less accurate in predicting wrinkling profiles than BBC2008 and CPB06ex2 models [^R0385].

# Equations
- Von Mises condition in principal stresses: $\sqrt{\tfrac{1}{2}[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2]}=\sigma_f$, where $\sigma_i$ are principal stresses and $\sigma_f$ is the uniaxial flow stress [^R0412][^R0567].
- Equivalent stress from deviatoric stress: $\sigma_{vm}=\sqrt{3J_2}=\sqrt{\tfrac{3}{2}S_{ij}S_{ij}}$, where $J_2$ is the second deviatoric invariant and $S_{ij}$ the deviatoric stress tensor [^R0043][^R0040].
- Yield function: $f=\sqrt{3J_2}-\sigma_y=0$, where $\sigma_y$ is the uniaxial yield stress [^R0043][^R0077].
- Plane stress ellipse: $\sigma_1^2+\sigma_2^2-\sigma_1\sigma_2=\sigma_f^2$, where $\sigma_1,\sigma_2$ are in-plane principal stresses [^R0412][^R0051].
- Pure-shear yield stress: $k=\sigma_T/\sqrt{3}$, where $\sigma_T$ is the uniaxial tensile yield stress [^R0047][^R0100].
- Shear strain energy per unit volume: $E=\tfrac{1}{6G}[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2]$, where $G$ is the shear modulus [^R0031].
- Equivalent strain increment: $d\varepsilon_{eq}=\tfrac{2}{\sqrt{3}}\sqrt{d\varepsilon_1^2+d\varepsilon_1 d\varepsilon_2+d\varepsilon_2^2}$, where $d\varepsilon_1,d\varepsilon_2$ are principal strain increments [^R0320].

# Practical guidance
- Unless otherwise stated, use the von Mises criterion for ductile metal problems [^R0412].
- In failure analysis, when the von Mises criterion is chosen only a tensile strength must be entered; for ductile materials this corresponds to the yield stress [^R0077].
- Use it for isotropic ductile metals; for pressure-dependent or anisotropic materials it is not suitable [^R0100][^R0559].

# Related concepts

- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [effective stress](/plasticity/effective-stress.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [yield locus](/plasticity/yield-locus.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [deviatoric stress](/plasticity/deviatoric-stress.md)
- [flow stress](/plasticity/flow-stress.md)
- [yield stress](/plasticity/yield-stress.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 1, 2
[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 6
[^R0038]: Slides on Yield Criteria (2018), p. 15, 16
[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 5, 10, 11, 12
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 18, 23, 24, 25, 26, 33, 41, 49, 100, 103, 139
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 2
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 1, 6, 24, 30, 33, 69, 70, 150, 155, 156, 200
[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 7, 23, 24
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 226, 234, 283, 284, 286, 300, 325, 364, 484
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 87, 99, 100
[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 1, 2, 7
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 6, 7
[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 11, 12, 13, 14
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 39, 43
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 28, 29
[^R0133]: Fundamentals of Metal Forming (), p. 8, 15
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 1, 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 78, 87
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 84, 85, 123, 124
[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 3
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 11
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 7
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 54, 55, 56, 57, 58, 60, 61, 68, 69, 72, 228, 293, 294
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 11
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10, 11, 13, 16
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8, 9
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 8
