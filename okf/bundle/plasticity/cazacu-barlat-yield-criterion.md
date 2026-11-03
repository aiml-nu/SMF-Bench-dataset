---
type: Model
title: Cazacu-Barlat yield criterion
description: The Cazacu-Barlat yield criterion is an orthotropic extension of Drucker's isotropic criterion that generalises the stress-deviator invariants to anisotropic forms, suited to HCP tension/compression asymmetry.
tags:
- yield criterion
- anisotropy
- orthotropy
- hcp
- drucker
- cazacu-barlat
sources:
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Cazacu-Barlat criterion is an orthotropic extension of Drucker's isotropic yield criterion. It generalises the second and third stress-deviator invariants to orthotropic forms that are insensitive to pressure and invariant to the material symmetry group, and substitutes them into an isotropic criterion [^R0041][^R0407]. It is suited to HCP materials with tension/compression asymmetry [^R0407].

# Key facts
### Formulation
- Anisotropy is introduced by generalising the second and third stress-deviator invariants to orthotropic forms and substituting them into an isotropic criterion [^R0041].
- The orthotropic Drucker-based criterion is obtained by generalising the stress-deviator invariants J2 and J3 with representation theorems [^R0041][^R0407].

### Parameters
- In plane stress the criterion has 10 anisotropy coefficients plus a constant c [^R0041][^R0407].
- The 10 coefficients plus c are determined from uniaxial yield stresses and strain ratios (r-values) in five orientations and the equibiaxial yield stress [^R0041][^R0407].
- In 3D the criterion involves 18 material parameters [^R0041].

### Applicability
- The CPB05 criterion, a related extension, captures the tension/compression asymmetry of magnesium and titanium alloys [^R0407].

# Equations
- Orthotropic Drucker-type criterion: $f=J_2^{o\,3}-c\,J_3^{o\,2}=\sigma_{\text{ref}}^{6}$, where $J_2^o$ and $J_3^o$ are generalised deviatoric invariants, $c$ is a constant, and $\sigma_{\text{ref}}$ is a reference stress [^R0041].
- Isotropic Cazacu-Barlat HCP yield function: $f = (J_2)^{3/2} - c J_3 = \sigma_Y^3$, where $J_2$ and $J_3$ are stress-deviator invariants, $c$ is set from tensile and compressive yield stresses, and $\sigma_Y$ is the pure shear yield stress [^R0407].
- Note: the sources give the exponent of the reference stress differently (sixth power in the orthotropic form versus cube in the isotropic form); both are reported as given [^R0041][^R0407].

# Related concepts

- [drucker yield criterion](/plasticity/drucker-yield-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)

[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 4, 5, 6
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 40, 41, 42, 43
