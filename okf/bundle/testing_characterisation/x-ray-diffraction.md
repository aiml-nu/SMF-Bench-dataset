---
type: Test Method
title: x-ray diffraction
description: Non-destructive X-ray diffraction method that infers surface residual stress from changes in lattice plane spacing, typically using the sin2psi approach.
tags:
- xrd
- residual stress
- sin2psi
- lattice strain
- non-destructive testing
- bragg diffraction
sources:
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
- id: R0348
  resource: /references/R0348.md
  title: Residual Stresses and the Bauschinger Effect
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
X-ray diffraction (XRD) measures residual stress non-destructively by treating the crystal lattice as a very small strain gauge. Stress changes the spacing of lattice planes from their stress-free value, and the stress is derived from these spacing changes using Bragg's law. The technique is essentially restricted to the surface because X-ray penetration is very shallow. [^R0313][^R0308][^R0306]

# Key facts

### Principle and scope
- XRD is considered non-destructive for surface stresses; combining it with layer removal to obtain a depth profile makes the overall method destructive. [^R0313][^R0306]
- X-ray diffraction is the only non-destructive method for surface residual stress measurement and is basically restricted to the surface. [^R0306]
- Only surface stresses are measured, since lattice misorientation from residual stress is greatest along the axis of maximum shear. [^R0348]
- Only XRD, neutron diffraction, synchrotron and Raman have the resolution needed to measure micro residual stresses within the microstructure. [^R0313]
- XRD is the most commonly used residual stress method because of its speed and ease. [^R0348]

### Method and sin2psi
- A monochromatic beam diffracts from polycrystalline material at a set angle, and the shift in lattice spacing gives the strain. [^R0308]
- For a biaxial first kind surface stress, lattice strain varies linearly with sin2psi, which underlies the sin2psi method using several oblique tilt angles. [^R0306]
- The residual stress is obtained from interplanar strain measured at several psi angles, using elastic and isotropic assumptions with Young's modulus and Poisson's ratio. [^R0308]
- Measurement of a complete surface stress state of a rolled armco iron sheet took about 2.5 hours using multiple azimuths and tilt angles. [^R0306]
- In a validation on aluminium, the Al {422} peak (136 to 139 degrees 2-theta) was scanned with sixteen tilt scans between 0 and 60 degrees psi, using an X-ray elastic constant (1/2)S2 of 19.07 TPa^-1 from literature. [^R0314]
- The (110) planes at 2theta about 44.456 degrees were used instead of the more common (310) planes because the signal from the thin material was weak. [^R0308]

### Resolution, depth and portability
- XRD has a spatial resolution of 1-2 mm down to tens of micrometres and a penetration depth of about 10-30 micrometres depending on material and source. [^R0313]
- Portable diffractometers allow XRD measurements on pipelines, welds and bridges in the field. [^R0313]
- A major disadvantage is the restriction on specimen size and geometry: the X-ray beam must reach the measurement area and the diffracted beam must reach the detector without obstruction; rough surfaces also cause problems. [^R0313]

### Repeatability and uncertainty
- In an inter-laboratory French study with 16 laboratories and 21 XRD instruments, the mean stress was about -469 MPa with a standard deviation of 36 MPa; the largest error sources were peak fitting software and the operator. [^R0313]
- Choice of peak fitting routine noticeably affects the repeatability of XRD results on shot peened steel. [^R0313]
- The error band reported by XRD reflects only counting statistics scatter and should not be confused with the full measurement uncertainty. [^R0313]
- X-ray reconstructed stresses showed a negative bias for negative radii, which contributed most of the disagreement with neutron results. [^R0314]
- In coined 1.5 mm UHB 15N20, measured compressive stress reached about 1500 MPa and no tensile stress was detected, unlike the FEM result. [^R0308]

### Related phase analysis
- Retained austenite in as-received QP980 was measured by XRD as about 16.2 vol%, higher than the EBSD value, because thin-film austenite is not visible to EBSD. [^R0357]
- In situ high-energy XRD (HEXRD) measures lattice strain from shifts of Debye ring diffraction peaks during tension and tracks austenite fraction from peak intensity changes. [^R0357]

# Equations
- Lattice strain at tilt angle psi for biaxial surface stress: $\varepsilon_{\psi} = \frac{1+\nu}{E}\,\sigma\,\sin^{2}\psi - \frac{\nu}{E}(\sigma_1+\sigma_2)$, where $E$ is Young's modulus, $\nu$ is Poisson's ratio, $\sigma$ is stress and $\psi$ is the tilt angle from the surface normal. The source states only the linear dependence on $\sin^2\psi$. [^R0306]
- Strain from interplanar spacing change: $\varepsilon = \frac{d_n - d_i}{d_i}$, where $d_n$ is the spacing in direction psi and $d_i$ is the initial stress-free spacing. [^R0308]
- Stress from interplanar strain (sin2psi method): $\sigma = -\frac{E}{1+\nu}\cdot\frac{d_n-d_i}{d_i\,\sin^2\psi}$, where $E$ is Young's modulus, $\nu$ is Poisson's ratio, $\psi$ is the tilt angle and $d_i$ is the stress-free spacing. [^R0308]

# Practical guidance
- Use several tilt angles psi (the validation used sixteen tilts between 0 and 60 degrees) so that the sin2psi relation can be fitted. [^R0306][^R0314]
- Report and compare peak fitting choices and operator effects, since these dominate scatter between laboratories. [^R0313]
- Do not treat the reported counting-statistics error band as the full measurement uncertainty. [^R0313]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [sin squared psi method](/testing_characterisation/sin2psi-method.md)
- [neutron diffraction](/testing_characterisation/neutron-diffraction.md)
- [residual stress of the first kind](/springback_residual/residual-stress-of-the-first-kind.md)
- [residual stress of the second kind](/springback_residual/residual-stress-of-the-second-kind.md)
- [micro residual stress](/springback_residual/micro-residual-stress.md)
- [measurement uncertainty](/testing_characterisation/measurement-uncertainty.md)
- [synchrotron diffraction](/testing_characterisation/synchrotron-diffraction.md)
- [surface superposition contour method](/testing_characterisation/surface-superposition-contour-method.md)
- [beam dissection method](/testing_characterisation/beam-dissection-method.md)
- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)

[^R0306]: Introduction to Residual Stress (1987), p. 6, 7
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 2, 3, 5, 6
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 10, 11, 20, 23, 30, 31, 32
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 5, 6, 8
[^R0348]: Residual Stresses and the Bauschinger Effect (1965), p. 9
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 5, 22
