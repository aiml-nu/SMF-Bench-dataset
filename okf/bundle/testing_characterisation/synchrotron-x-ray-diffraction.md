---
type: Test Method
title: synchrotron x-ray diffraction
description: High-energy synchrotron X-ray diffraction is a penetrating, high-resolution technique used to measure phase fractions, texture, strain, micro-strain and dislocation density in sheet metal during forming and loading.
tags:
- synchrotron
- x-ray diffraction
- retained austenite
- residual strain
- in-situ testing
- texture
aliases:
- synchrotron X-ray diffraction
sources:
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
High-energy synchrotron X-ray diffraction uses intense, highly penetrating X-rays to probe the interior of metal sheets and components. Compared with laboratory X-rays, it penetrates much deeper and supports fine-resolution strain mapping. It can be combined with in-situ loading or with digital image correlation during forming.

# Key facts

### Penetration and resolution
- High-energy synchrotron X-rays penetrate far deeper than lab X-rays and allow fine-resolution strain mapping [^R0311]
- Third generation synchrotron sources provide intense high-energy X-rays much more penetrating than laboratory X-rays, enabling sub-surface residual strain mapping with spatial resolution down to about 0.5 micrometres in some cases [^R0311]
- A 105 keV beam (wavelength 0.01165 nm) penetrates the full sheet thickness, giving volumetric RAVF measurements, unlike Cu K-alpha lab diffraction, which penetrates only several microns [^R0289]

### Retained austenite measurement
- High-energy X-ray diffraction is used to measure retained austenite volume fraction (RAVF) in formed parts and retained austenite fraction with deep penetration through the sheet thickness [^R0289]
- Combined 3D digital image correlation and high-energy synchrotron X-ray diffraction is proposed for measuring retained austenite during stamping [^R0289]
- Crystallographic texture can bias the initial retained austenite measurement because the X-ray beam may not be at normal incidence everywhere [^R0289]
- Each diffraction measurement used an 8 s exposure with multiple Debye ring images summed for better statistics [^R0289]

### In-situ tensile measurement
- In-situ synchrotron diffraction measured texture at 0 kN, 2 kN and 6 kN in transmission geometry in the middle of the gauge section during tensile deformation [^R0009]
- Debye-Scherrer rings were integrated with Fit2D to obtain peak profiles used for crystallite size, micro-strain and dislocation density [^R0009]
- In-situ X-ray diffraction under load measures phase-resolved texture, micro-strain and dislocation density during tensile testing [^R0009]

### Fatigue residual strain mapping
- Overload in fatigue induces compressive residual strains near the crack flanks and just ahead of the crack tip, mapped at 25 micrometre resolution in an Al-Li compact tension specimen [^R0311]

# Equations
- Wavelength for the 105 keV beam: $\lambda = 0.01165\ \text{nm}$ (photon energy 105 keV) [^R0289]

# Practical guidance
- Account for crystallographic texture when measuring retained austenite, since beam incidence may not be normal everywhere [^R0289]

# Related concepts

- [micro-strain](/hardening_microstructure/micro-strain.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [retained austenite volume fraction](/hardening_microstructure/retained-austenite-volume-fraction.md)
- [residual stress](/springback_residual/residual-stress.md)
- [x-ray diffraction residual stress measurement](/testing_characterisation/x-ray-diffraction-residual-stress-measurement.md)

[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 3
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 5, 12
[^R0311]: Residual stress and its role in failure (2007), p. 14, 15
