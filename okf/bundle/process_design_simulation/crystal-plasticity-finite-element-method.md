---
type: Model
title: crystal plasticity finite element method
description: Crystal plasticity finite element method (CPFEM) resolves slip on crystallographic slip systems within grains of a polycrystal, linking microstructure and orientation to continuum finite element mechanics.
tags:
- crystal plasticity
- finite element
- polycrystal
- slip systems
- texture
- dual-phase steel
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Crystal plasticity finite element method (CPFEM) is a finite element framework that models plastic deformation from slip on crystallographic slip systems within grains of a polycrystal. It is a full-field approach that resolves crystal orientation and phase arrangement and links them to continuum mechanics. Slip-system-level constitutive laws are solved at each integration point, often with dislocation-density hardening. [^R0003][^R0094][^R0009]

# Key facts

### Formulation
- The total deformation gradient is split multiplicatively, F = Fe·Fp, and the plastic velocity gradient is the sum of slip rates over all slip systems. [^R0003][^R0017]
- The stress update is done per integration point, with Fp updated by a Newton-Raphson scheme on a residual combining plastic velocity gradient, implicit flow rule and a determinant constraint. [^R0003]
- Resolved shear stress on each slip system is computed from the 2nd Piola-Kirchhoff stress via Schmid tensors; non-Schmid corrections weighted by coefficients a1, a2, a3 are added to the effective stress. [^R0003]
- Dislocation-density based laws give a more accurate representation of temperature-dependent metal plasticity than purely phenomenological laws. [^R0003]
- Hardening is driven by mobile and geometrically necessary dislocation densities. [^R0003]

### Slip systems
- For BCC ferrite, 24 slip systems from the {110}<111> family are considered, with slip allowed in positive and negative directions. [^R0003]
- Symmetry operators of the cubic group are applied to the pole directions. [^R0003]
- One study used the {112} slip family for ferrite, treating it as a BCC crystal at room temperature. [^R0017]
- The {112} slip family was used with viscoplastic exponent m set to 60 to minimise rate dependency. [^R0017]

### Capabilities
- CPFE models handle complex internal and external boundary conditions and capture microstructural development and anisotropic elasto-plastic behaviour. [^R0003]
- CP-FEM captures stress and strain gradients inside individual grains and explicitly represents grain boundaries and crystal geometry, even with linear elements. [^R0407]
- Crystal plasticity captures stress concentrations at ferrite grain boundaries caused by orientation mismatch, which J2 plasticity cannot represent, and gives higher stresses in general. [^R0017]
- CPFEM captures the effect of grain orientation, complex visco-plastic deformation and length-scale effects of microstructural features, which homogeneous macroscopic plasticity models cannot capture for two-phase microstructures. [^R0009]
- CPFEM bridges polycrystalline texture and macroscopic mechanical properties and opens the way to better consideration of metal anisotropy in forming and process simulations. [^R0094]

### Applications and validation
- Crystal plasticity models have been used to study void initiation, crack formation and interfacial decohesion in dual-phase steels; non-uniform deformation of martensite and ferrite is a main cause of failure. [^R0003]
- Simulated orientations were compared with experimental EBSD pole figures from a tensile sample to validate texture predictions. [^R0003]
- In a dual-phase model, martensite was modelled with isotropic J2 plasticity and combined with the ferrite crystal plasticity subroutine in a single-layer 3D RVE built from an EBSD map of DP600; the author reported no sensitivity to cell size. [^R0003]
- For Ti-6Al-4V, the CPFEM homogenised polycrystal stress-strain curve matched the experimental tensile response up to uniform elongation. [^R0009]

### Limitations and cost
- CP-FEM is rarely used for component-scale sheet forming because cost grows with grain count; a 500 nodes per edge model (5003 elements) requires inverting a matrix of order N squared. [^R0407]
- Full-field CPFEM models are usually too time consuming for through-process modelling without appropriate numerical strategies; FFT-based full-field methods require much less computer time. [^R0094]
- Element distortion at large inelastic deformation can undermine CP-FEM accuracy, which may be addressed by advanced mesh refinement. [^R0407]
- Crystal plasticity is more costly than J2 plasticity. [^R0003][^R0017]
- A single calibrated ferrite parameter set fitted to the largest grain size did not predict smaller-grain DP microstructures well. [^R0017]
- Calibration scales MP, SE and ETG differ in accuracy; the MP scale was easier to calibrate and faster, and was preferred for uniaxial strain state modelling. [^R0003]

# Equations
- $\boldsymbol{F}=\boldsymbol{F}^e\cdot\boldsymbol{F}^p$: total deformation gradient $\boldsymbol{F}$ equals elastic part $\boldsymbol{F}^e$ times plastic part $\boldsymbol{F}^p$. [^R0003][^R0017]
- $\boldsymbol{S}^\alpha=\boldsymbol{s}^\alpha\otimes\boldsymbol{n}^\alpha$: Schmid tensor for slip system $\alpha$, outer product of slip direction $\boldsymbol{s}$ and slip plane normal $\boldsymbol{n}$. [^R0003]
- $\tau^\alpha=\boldsymbol{F}^{eT}\boldsymbol{F}^e:\boldsymbol{\sigma}:\boldsymbol{S}^\alpha$: resolved shear stress on slip system $\alpha$ from the second Piola-Kirchhoff stress $\boldsymbol{\sigma}$ projected by $\boldsymbol{S}^\alpha$. [^R0003]
- $\tau_{eff}^{\alpha}=\tau^{\alpha}+\tau_{ns}^{\alpha}-\tau_{pass}^{\alpha}$: effective resolved shear stress, with $\tau_{ns}$ the non-Schmid contribution and $\tau_{pass}$ the passing (long-range) stress. [^R0003]
- $\dot{\gamma}^{\alpha}=\rho_M^{\alpha} b\, v^{\alpha}$: shear rate from mobile dislocation density $\rho_M$, Burgers vector magnitude $b$ and dislocation velocity $v$. [^R0003]
- $v=\left(\frac{1}{v_{dr}}+\frac{1}{v_{th}}\right)^{-1}$: combined velocity as geometric average of drag-limited $v_{dr}$ and thermally activated $v_{th}$ velocities. [^R0003]
- $\dot{\gamma}^{(\alpha)} = \dot{\gamma}_0 (\tau^{(\alpha)}/s^{(\alpha)})^{1/m} \text{sign}(\tau^{(\alpha)})$: power-law shear rate on slip system $\alpha$, with reference rate $\dot{\gamma}_0$, resolved stress $\tau$, slip resistance $s$ and rate sensitivity $m$. [^R0017]

# Practical guidance
- Recalibrate hardening parameters for each ferrite grain size rather than reusing one parameter set. [^R0017]
- Use FFT-based full-field methods where computational time is critical for through-process modelling. [^R0094]
- Consider advanced mesh refinement to limit element distortion at large inelastic strains. [^R0407]
- For uniaxial strain state modelling, the MP calibration scale was preferred for ease and speed of calibration. [^R0003]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [slip system](/plasticity/slip-system.md)
- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [pole figure](/testing_characterisation/pole-figure.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [dislocation density based hardening](/hardening_microstructure/dislocation-density-based-hardening.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [slip system hardening](/hardening_microstructure/slip-system-hardening.md)
- [jacobian consistent tangent](/process_design_simulation/jacobian-consistent-tangent.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [mobile dislocation density](/hardening_microstructure/mobile-dislocation-density.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 30, 31, 33, 39, 40, 75, 76, 85, 87, 145, 147, 170, 171, 172, 173, 174, 243, 244
[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 2, 3, 4
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 20, 22, 27, 28, 36, 50, 51, 54, 55, 66, 74
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 8, 9
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 99, 100
