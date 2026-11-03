---
type: Test Method
title: x-ray diffraction residual stress measurement
description: Non-destructive X-ray diffraction method that infers residual stress from lattice plane spacing shifts (Bragg angle changes), typically via the sin²ψ method, with lab X-rays sampling only near-surface layers.
tags:
- residual stress
- x-ray diffraction
- sin2psi
- lattice strain
- non-destructive testing
- bragg law
sources:
- id: R0122
  resource: /references/R0122.md
  title: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0315
  resource: /references/R0315.md
  title: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
X-ray diffraction residual stress measurement uses the crystal lattice as a strain gauge: shifts in lattice plane spacing, seen as Bragg angle shifts, give the strain from which macroscopic residual stress is calculated under linear elastic assumptions [^R0315][^R0311][^R0309]. It is non-destructive, and the commonly used sin²ψ method is applied to near-surface material [^R0311]. A high-resolution variant uses a small fixed beam and rotated sample to reach greater depth resolution [^R0122].

# Key facts

### Probing depth and resolution
- Laboratory X-rays probe only micrometres to a few hundred micrometres [^R0315][^R0122].
- X-ray penetration is extremely shallow, below 10 micrometres, so plane stress is assumed in the diffracting surface layer [^R0309].
- X-ray diffraction gives the arithmetic average stress in the irradiated volume, whose depth is governed by the linear absorption coefficient of the material [^R0309].
- For steel with Cu K-alpha radiation at the (222) reflection, about 95% of the diffracted signal comes from the top 5.5 micrometres, so layer removal is needed for depth profiles [^R0311].
- A high-resolution X-ray method with a small beam (0.05 mm x 2.5 mm) fixed in location and orientation achieves depth resolution similar to synchrotron X-ray diffraction, around 0.05 mm effective resolution [^R0122].
- Conventional neutron and synchrotron diffraction achieved spatial resolutions of about 0.1 to 0.3 mm, and neutron measurements were limited by low intensity and poor resolution [^R0122].

### Measurement conditions
- A high 2theta diffraction peak is preferred because it gives higher sensitivity to strain [^R0309].
- Measurements at 2theta greater than about 120 degrees give good precision [^R0315].
- Sample rotations are counter-rotated about the surface normal so the beam spot keeps a designated orientation; the counter-rotation angle depends on the Bragg angle and tilt angle [^R0122].
- Multiple reflections such as (211) and (310) for steel, and (311), (331), (420) for AA6022, are averaged to suppress intergranular strain effects [^R0122].
- Traditional symmetric Bragg-Brentano geometry is unsuitable for highly textured thin-film specimens [^R0309].
- Specimen and instrument alignment must generally be within 0.001 in, where an error of 0.001 in gives roughly 2 ksi stress error [^R0315].

### Limitations and corrections
- Anisotropy can cause x-ray elastic constants to differ by up to 40 percent from bulk values, and coarse grains and rough surfaces cannot be measured reliably [^R0315].
- Lattice strain is largely insensitive to plastic strain because dislocation motion leaves the lattice spacing unaltered; plasticity affects it only at second order [^R0311].
- Diffraction elastic constants are needed because different hkl grain families have different stiffnesses [^R0311].
- In the sin²ψ method the strain-free lattice spacing can be replaced by a reference value with negligible error [^R0311].
- Stress balance (zero net force) and bending moment balance are enforced on the measured profile to correct for intergranular strain effects [^R0122].
- Mechanical relaxation methods are destructive and time consuming, cannot be repeated for statistical significance, and cannot measure microstresses, unlike X-ray diffraction [^R0315].

# Equations
- Bragg's law: $2d_{hkl}\sin\theta_{hkl}=\lambda$, where $d_{hkl}$ is the lattice plane spacing of the (hkl) family, $\theta_{hkl}$ the Bragg peak angle and $\lambda$ the X-ray wavelength [^R0309][^R0311].
- Lattice strain from shift in diffraction angle: $\varepsilon_{hkl} = \frac{d_{hkl}-d^0_{hkl}}{d^0_{hkl}} = -\cot\theta\,\Delta\theta$, where $d^0_{hkl}$ is the strain-free spacing and $\Delta\theta$ the shift in radians [^R0311].
- sin²ψ relation: $\frac{d_\psi-d_0}{d_0} = \frac{1+\nu}{E}\sigma_\phi\sin^2\psi - \frac{\nu}{E}(\sigma_{11}+\sigma_{22})$, where $E$ is Young's modulus, $\nu$ Poisson's ratio, and $\sigma_{11}$, $\sigma_{22}$ the in-plane principal stresses; the slope of $d_\psi$ versus $\sin^2\psi$ gives the in-plane stress [^R0311].
- Stress balance for intergranular strain correction: $\int\sigma_{xx}\,dy\,dz = 0$, with $\sigma_{xx}$ the axial stress and $y,z$ cross-section coordinates [^R0122].
- Bending moment balance: $\int_{-t/2}^{t/2} y\,\sigma_{xx}\,dy = 0$, with $t$ the sheet thickness and $y$ the through-thickness coordinate [^R0122].

# Practical guidance
- Use a high 2theta peak (above about 120 degrees) for precision [^R0309][^R0315].
- Use multiple reflections and average them to suppress intergranular strain effects [^R0122].
- Keep specimen and instrument alignment within 0.001 in to limit stress error [^R0315].
- Avoid symmetric Bragg-Brentano geometry for highly textured thin films [^R0309].
- Remove layers to obtain depth profiles with lab X-rays [^R0311].

# Related concepts

- [sin squared psi method](/testing_characterisation/sin2psi-method.md)
- [residual stress](/springback_residual/residual-stress.md)
- [through-thickness residual stress](/springback_residual/through-thickness-residual-stress.md)
- [intergranular strain](/testing_characterisation/intergranular-strain.md)
- [diffraction elastic constants](/testing_characterisation/diffraction-elastic-constants.md)
- [grazing incidence x-ray diffraction](/testing_characterisation/grazing-incidence-x-ray-diffraction.md)
- [plane stress](/plasticity/plane-stress.md)
- [lattice strain](/testing_characterisation/lattice-strain.md)

[^R0122]: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw (2014), p. 1, 2, 3, 4, 5
[^R0309]: Analysis of residual stresses (2012), p. 3
[^R0311]: Residual stress and its role in failure (2007), p. 12, 13, 14
[^R0315]: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method (2008), p. 2, 3, 10, 11, 13
