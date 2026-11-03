---
type: Property
title: geometrically necessary dislocation density
description: Geometrically necessary dislocation density is the dislocation density needed to accommodate lattice curvature during plastic deformation, used to flag regions of possible microstructure change and as a measure of stored energy and plastic strain.
tags:
- dislocations
- plasticity
- lattice curvature
- stored energy
- microstructure
- hardening
sources:
- id: R0005
  resource: /references/R0005.md
  title: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Geometrically necessary dislocation (GND) density is the dislocation density required to accommodate lattice curvature produced during plastic deformation. It is described by a dislocation density tensor, defined from the curl of the inverse elastic deformation, with dimension of inverse length. It is used to identify regions of potential microstructure change and as a measure of stored energy and plastic strain.

# Key facts

### Role and meaning
- GNDs compensate for lattice curvature during plastic deformation and can identify regions of potential microstructure change. [^R0005]
- The dislocation density tensor is the rotational part of the inverse of the elastic deformation and has the dimension of an inverse length. [^R0007]
- The tensor introduces an intrinsic length scale and is used as an intrinsic length scale hardening variable. [^R0007]
- Higher GND density indicates higher plastic deformation and higher stored energy. [^R0282]

### Contact-loading observations
- Larger contact sizes produce a GND density concentration that extends deeper under the contact. [^R0005]
- The depth where the high GND band begins is independent of contact size, whereas the maximum depth shows a strong positive dependence on contact size. [^R0005]

### Measured values
- Average GND density rose from 2.35 to 2.80 to 3.06 (x10^14 per m^2) from as-received to uniaxial end to biaxial end. [^R0282]

# Equations
- $\alpha = \mathrm{curl}(E^e)^{-1}$, where $\alpha$ is the dislocation density tensor and $E^e$ is the elastic deformation. The curl of the inverse elastic deformation introduces an intrinsic length scale. [^R0007]

# Practical guidance
- GND maps can be used to identify regions of potential microstructure change. [^R0005]

# Related concepts

- [lattice rotation](/hardening_microstructure/lattice-rotation.md)
- [dislocation traceline](/hardening_microstructure/dislocation-traceline.md)
- [plastic strain energy density](/hardening_microstructure/plastic-strain-energy-density.md)
- [lattice curvature](/hardening_microstructure/lattice-curvature.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [in-situ EBSD](/testing_characterisation/in-situ-ebsd.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)

[^R0005]: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts (2022), p. 19
[^R0007]: Some elements of microstructural mechanics (2003), p. 10
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 5, 6
