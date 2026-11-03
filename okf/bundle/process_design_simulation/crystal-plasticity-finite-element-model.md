---
type: Model
title: crystal plasticity finite element model
description: 'Crystal plasticity finite element model: a meso-scale FE framework in which slip on crystallographic systems governs polycrystal deformation, with slip-system hardening and multiplicative elastic-plastic deformation gradient decomposition solved by Newton-Raphson iteration.'
tags:
- crystal plasticity
- fe modelling
- polycrystal
- slip systems
- hardening
- ebsd
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The crystal plasticity finite element model (CP-FEM) is a meso-scale finite element approach in which each grain is represented by crystallographic slip-system plasticity, so that slip on crystallographic systems governs deformation. It links meso-scale slip behaviour to macro-scale response and can predict local behaviour that controls damage [^R0013][^R0357]. Implementations take grain orientations from EBSD maps or synthetic microstructures and solve the constitutive update with a Newton-Raphson scheme on the plastic deformation gradient [^R0006][^R0003].

# Key facts

### Constitutive framework and numerical solution
- Slip-system dislocation-density-based hardening is integrated with a multiplicative elastic-plastic deformation gradient decomposition in the finite element solver [^R0003].
- The plastic deformation gradient is updated with a Newton-Raphson scheme using a fully consistent 4th-order tangent built from the elastic right Cauchy-Green tensor, the inverse plastic deformation gradient and the shear-rate sensitivity dgamma_dot/dtau [^R0003].
- The tangent is inverted as a 9x9 matrix, and the plastic deformation gradient increment is minus the inverse tangent times the residual vector; the code requires a check for tangent invertibility [^R0003][^R0003].
- Inner iterations on the plastic deformation gradient stop when the residual norm falls below about 1e-6; if the residual grows, the guess is relaxed by a scale factor of 0.95 toward the previous iterate [^R0003][^R0003][^R0003][^R0003].
- Outer iterations update slip-system dislocation densities until the relative change falls below about 1e-3, with a maximum of 1000 iterations for each loop [^R0003][^R0003][^R0003].

### Power-law and Voce-type model (multiphase steels and 316H)
- Slip is described with a power-law rate equation and Voce hardening of the slip resistance [^R0357].
- Slip is modelled with 24 slip systems (12 {110}<111> and 12 {112}<111>) for BCC and BCT phases, and 12 {111}<110> FCC slip systems for austenite before transformation [^R0357][^R0357].
- The model predicts local stress, strain and transformation in multiphase steels, and macro stress relaxation and grain-level lattice strains in 316H stainless steel at 550 C [^R0357][^R0013].

### Representative volumes and mesh
- A representative volume of 226 synthetic grains with random texture was built in DREAM.3D and meshed with 32,768 linear brick elements (C3D8), with slip on the 12 {111}<110> systems of FCC 316H [^R0013].
- A 250 by 250 mesh of four-node quadrilateral elements, each about 200 nm, was taken directly from a 50 by 50 micrometre EBSD map under generalized plane strain [^R0357][^R0357].
- Grain boundary sliding is not included; this is acceptable for the grain sizes modelled but becomes significant for much smaller grains [^R0013].
- For clone studies, the initial mesh had about 500,000 hexahedron elements in the gage region, with 16–18 elements through thickness for clones 1.x and 10–12 for clones 5.x [^R0006].

### Boundary conditions and comparison with clone experiments
- For clones 1.x, CP-FEM predicted strain accumulating in the parent grains on either side of the twin, whereas experiments showed strain first in the twin; this mismatch was not explained by lateral boundary conditions [^R0006][^R0006][^R0006].
- For clones 5.x, CP-FEM predicted strain evenly through the twin grain and a shear band in the upper parent grain, in very good agreement with DIC [^R0006].
- Fixed-fixed boundary conditions gave slightly larger strain concentrations than laterally free conditions, but both gave the same locations of strain accumulation [^R0006][^R0006].
- Lattice strain is compared with in situ HEXRD by averaging elastic strain over elements whose plane normal lies within a tolerance angle of the loading direction; the tolerance is 2 degrees in experiment but was raised to 10 degrees in the smaller model [^R0357].

# Equations
- $\boldsymbol{F}=\boldsymbol{F}_e\boldsymbol{F}_p$: multiplicative decomposition of the total deformation gradient $\boldsymbol{F}$ into elastic ($\boldsymbol{F}_e$, lattice stretch and rotation) and plastic ($\boldsymbol{F}_p$, crystallographic slip) parts [^R0013].
- $\dot{\gamma}_i=\dot{\gamma}_0\left|\tau_i/g_i\right|^{1/m}\mathrm{sign}(\tau_i)$: power-law slip rate on system $i$, where $\dot{\gamma}_0$ is the reference slip rate, $\tau_i$ the resolved shear stress, $g_i$ the slip resistance and $m$ the strain rate sensitivity exponent [^R0357].
- $g_i=g_0^i+(g_s^i+\theta_1^i\gamma)\left[1-\exp\left(-\theta_0^i\gamma/g_s^i\right)\right]$: Voce-type hardening, where $g_0$ is initial resistance, $g_s$ saturation resistance, $\theta_0$ and $\theta_1$ hardening parameters and $\gamma$ accumulated slip [^R0357].
- $\boldsymbol{\sigma}=\frac{1}{\det(F)}FSF^T$, $S=\mathbb{C}^e:\frac{1}{2}(F_eF_e^T-I)$: Cauchy stress from the second Piola-Kirchhoff stress $S$, where $\mathbb{C}^e$ is the elastic stiffness and $F_e$ the elastic deformation gradient [^R0357].
- $\bar{\sigma}_{ij}=\frac{1}{V_T}\int\sigma_{ij}\,dV$: volume-averaged global stress over the representative volume, where $V_T$ is total volume and $\sigma_{ij}$ local stress [^R0013]. Global stress and strain are obtained by this volume averaging of integration-point values [^R0013].

# Practical guidance
- Check tangent invertibility in the code before inverting the 9x9 matrix [^R0003].
- If the inner residual grows, relax the guess by a factor of 0.95 toward the previous iterate [^R0003][^R0003].
- Use a lattice-strain averaging tolerance of 2 degrees for experimental comparison; the 10 degree tolerance used in the smaller model is a deliberate relaxation [^R0357].
- Neglecting grain boundary sliding is acceptable only for the grain sizes modelled; it becomes significant for much smaller grains [^R0013].

# Related concepts

- [hardening](/hardening_microstructure/hardening.md)
- [slip system](/plasticity/slip-system.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [crystal orientation](/testing_characterisation/crystal-orientation.md)
- [microstructure clone](/testing_characterisation/microstructure-clone.md)
- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [slip resistance](/hardening_microstructure/slip-resistance.md)
- [type III residual stress](/hardening_microstructure/type-iii-residual-stress.md)
- [creep inhomogeneity](/hardening_microstructure/creep-inhomogeneity.md)
- [deformation-induced martensite transformation](/hardening_microstructure/deformation-induced-martensite-transformation.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 201, 202, 221, 222, 224, 225
[^R0006]: Microstructure Clones (2025), p. 7, 8, 9, 13
[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 5, 8, 13, 15
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 9, 14, 16, 17, 22
