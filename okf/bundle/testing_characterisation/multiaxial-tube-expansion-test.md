---
type: Test Method
title: multiaxial tube expansion test
description: A servo-controlled tension-internal pressure test on welded tubular specimens to measure biaxial stress-strain curves and forming limits up to fracture.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A servo-controlled tension-internal pressure test on welded tubular specimens to measure biaxial stress-strain curves and forming limits up to fracture.

# Key facts

- The servo-controlled machine applies arbitrary linear stress paths to a tube using closed-loop control of axial force and internal pressure, and continuously measures axial and circumferential strain and axial curvature from yield to fracture.[^R0055]
- Tubular specimens of 0.7 mm cold rolled interstitial free steel were made by roller bending and laser welding, with 44.6 mm inner diameter and 200 mm length.[^R0055]
- Prestrain from tube fabrication makes flow stress differ between tube and cruciform specimens; the tube curves were shifted along the strain axis to connect smoothly with cruciform curves (shift between -0.002 and 0.004).[^R0055]
- Forming limit strains and stresses were obtained for linear stress paths in the first quadrant, with uniaxial and hydraulic bulge tests used where tube fracture occurred at the weld line or buckled near the chucks.[^R0055]

# Equations

- $\varepsilon_\theta^{s}=\ln\left(\frac{D_0+\Delta r}{D_0}\right)$ — circumferential surface strain from the outer diameter D_0 and average radial displacement Delta r[^R0055]
- $\sigma_\phi=\frac{P D}{4t}+\frac{T}{\pi D t}$ — axial stress at mid-wall from internal pressure P, axial load T, diameter D and wall thickness t (equilibrium form, approximated)[^R0055]

# Related concepts

- [yield function](/plasticity/yield-function.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [forming limit stress curve](/formability_failure/forming-limit-stress-curve.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 87, 88, 89, 90, 91
