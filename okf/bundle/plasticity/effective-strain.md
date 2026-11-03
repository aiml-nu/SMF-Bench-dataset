---
type: Property
title: effective strain
description: Scalar strain measure, derived from principal or general strain components via the von Mises relation, that compares multiaxial plastic deformation with uniaxial behaviour.
tags:
- effective strain
- von Mises
- equivalent strain
- plastic work
- flow curve
- strain ratio
sources:
- id: R0071
  resource: /references/R0071.md
  title: Strain Transformation equations
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0498
  resource: /references/R0498.md
  title: Application of Electrohydraulic Forming for low volume and prototype parts
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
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
Effective strain is a scalar measure of the combined strain state, equal to the uniaxial strain in uniaxial loading, and is used to compare multiaxial deformation across stress paths. It is conjugate to effective stress so that plastic work per unit volume equals the integral of effective stress with respect to effective strain. [^R0289][^R0559][^R0071][^R0412]

# Key facts

### Definition and relation to work
- Effective strain is also called equivalent strain and is written in terms of principal strain components. [^R0071]
- Effective strain is defined so that incremental plastic work per unit volume equals effective stress times the effective strain increment. [^R0151][^R0559]
- For a Von Mises material the incremental effective strain is sqrt(2/3) times the root of the sum of squares of principal strain increments, and it can be integrated to give the effective strain. [^R0412]
- For isotropic material the effective stress-strain curve coincides with the uniaxial curve. [^R0132]

### Proportional and non-proportional paths
- For proportional straining with constant strain ratios, total effective strain is sqrt(2/3) times the root of the sum of squared principal strains. [^R0151]
- For non-proportional strain paths the effective strain must be found by integrating the incremental value along the path. [^R0151]

### Plane stress and strain ratio
- In uniaxial tension the effective strain equals the major principal strain epsilon_1 (beta = -1/2). [^R0412]
- For plane stress with strain ratio beta, effective strain equals sqrt(4/3) times (1 + beta + beta^2) times epsilon1; with beta = 1 it is 2 epsilon1 and with beta = -1 it is 1.155 epsilon1. [^R0412][^R0559]
- For beta = 0 the effective strain reduces to 2/sqrt(3) times the major strain. [^R0412]
- Equal biaxial stretching gives effective strain twice the major strain, while uniaxial tension gives about 1.155 times it. [^R0132]
- In plane-strain with rigid plasticity or constant volume, d epsilon1 = -d epsilon3 and d epsilon2 = 0, so the effective strain increment is a fixed ratio to the major strain increment for a given yield function. [^R0578]

### Measurement and thickness
- Principal strains can be measured from a grid of printed circles: epsilon1 = ln(d1/d0) and epsilon2 = ln(d2/d0). [^R0412]
- Effective strain is computed from major, minor and thickness strains as the von Mises equivalent strain, and the thickness strain follows from constant volume. [^R0289]
- Worked example: a 5 mm circle deformed to 6.5 mm by 5.5 mm axes gives principal strains 0.26 and 0.1, thickness strain -0.36, and effective strain 0.37. [^R0317]
- Worked example with epsilon1 = 0.161 and beta = 0.5 gave effective strain 0.218 and effective stress about 432.6 MPa. [^R0412]

### Bulge and biaxial tests
- In biaxial tension at the pole of a bulge, the effective strain equals twice the membrane strain and equals minus the thickness strain. [^R0566]
- In the bulge test the effective strain at the pole of a spherical shell is twice the in-plane membrane strain. [^R0566]

### Area-based estimate and FEA
- For a material element whose cross-section grows from area A0 to A1, the approximate effective strain is the natural log of A1 over A0. [^R0317]
- A simple area estimate for the widest lily-shaped layer, radius growing from 0.1 mm to 2.1 mm, gives an effective strain of about 6.1, higher than the simulated maximum of 5.06, showing that FEA gradients make such estimates difficult. [^R0317]

### Process examples
- In normal-draft slab rolling the surface effective strain is about 0.4 and the core about 0.15, so surface strain is two to three times the core strain. [^R0317]
- Increasing the reduction from 1.3% to 12.5% reduces the ratio of max to min effective strain rate from about 100 to about 13. [^R0317]
- In the T-shape panel, maximum major and minor strains reached 0.25 and 0.07 at the corners. [^R0289]
- Preforming lowered the maximum effective strain in the formed DP500 blank from 0.6 to 0.4. [^R0498]

### Hardening law
- The hardening law sigma-bar = K epsilon-bar^n, with K and n material constants, can be applied in effective terms and reduces to the uniaxial law in uniaxial tension. [^R0412]

# Equations
- Effective strain for proportional loading, with epsilon_i principal true strains: $\bar\varepsilon=\left[\frac{2}{3}(\varepsilon_1^2+\varepsilon_2^2+\varepsilon_3^2)\right]^{1/2}$ [^R0151]
- Incremental form for a Von Mises material, with d epsilon_i principal strain increments: $\bar\varepsilon=\sqrt{\tfrac{2}{3}}\int\sqrt{d\varepsilon_1^2+d\varepsilon_2^2+d\varepsilon_3^2}$ [^R0412]
- Plastic work defining effective strain, with $\bar\sigma$ effective stress: $dw=\bar\sigma\,d\bar\varepsilon=\sigma_1 d\varepsilon_1+\sigma_2 d\varepsilon_2+\sigma_3 d\varepsilon_3$ [^R0151]
- von Mises effective strain from principal strains: $\varepsilon_{eff}=\sqrt{\frac{2}{3}\left[(\varepsilon_1-\varepsilon_2)^2+(\varepsilon_2-\varepsilon_3)^2+(\varepsilon_3-\varepsilon_1)^2\right]}$ [^R0289]
- Effective strain for a general strain state with shear components: $\bar\varepsilon=\frac{2}{3}\left[\varepsilon_x^2+\varepsilon_y^2+\varepsilon_z^2+2(\varepsilon_{xy}^2+\varepsilon_{yz}^2+\varepsilon_{zx}^2)\right]^{1/2}$ [^R0317]
- Plane-stress form with strain ratio beta = epsilon2/epsilon1 and major strain epsilon1: $\bar\varepsilon=\sqrt{\tfrac{4}{3}(1+\beta+\beta^2)}\,\varepsilon_1$ [^R0412][^R0559][^R0576]
- Thickness true strain under constant volume, with epsilon1 major and epsilon2 minor: $\varepsilon_3=-(\varepsilon_1+\varepsilon_2)=-(1+\beta)\varepsilon_1$ [^R0289][^R0412]
- Area-based effective strain for axisymmetric deformation, with A0 and A1 the initial and final areas (radii R0 and R1): $\varepsilon=\ln\frac{A_1}{A_0}=\ln\frac{\pi R_1^2}{\pi R_0^2}$ [^R0317]
- Power-law hardening in effective quantities, with K strength coefficient and n strain hardening exponent: $\bar\sigma=K\bar\varepsilon^{\,n}$ [^R0412]
- Bulge pole relation, with epsilon_phi membrane strain and epsilon_t thickness strain: $\varepsilon=2\varepsilon_\phi=-\varepsilon_t$ [^R0566]
- Plane-strain increment, with F_ps the plane-strain factor from the yield function: $\Delta\bar\varepsilon=F_{ps}\,\Delta\varepsilon_1$ [^R0578]

# Practical guidance
- For non-proportional paths, integrate the incremental effective strain along the path rather than using the total principal strains. [^R0151]
- Area-based estimates of effective strain may differ strongly from FEA results where strain gradients are steep, so they should be checked against simulation. [^R0317]

# Related concepts

- [effective stress](/plasticity/effective-stress.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [strain path](/formability_failure/strain-path.md)
- [work hardening hypothesis](/hardening_microstructure/work-hardening-hypothesis.md)
- [principal strain](/plasticity/principal-strain.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [equal biaxial stretching](/formability_failure/equal-biaxial-stretching.md)
- [uniaxial tension](/testing_characterisation/uniaxial-tension.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0071]: Strain Transformation equations (), p. 6
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 8, 9, 10
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 32
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 4, 5, 6
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 80, 295, 383, 384
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 74, 75, 80, 84, 85, 87, 88, 89, 90, 93, 106
[^R0498]: Application of Electrohydraulic Forming for low volume and prototype parts (2018), p. 4
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 13, 14
[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5, 6
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 7
