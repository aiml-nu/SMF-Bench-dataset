---
type: Defect
title: ductile damage
description: Ductile damage is the progressive loss of load-carrying capacity in metals through void nucleation, growth and coalescence, which ultimately leads to fracture.
tags:
- ductile damage
- void growth
- void coalescence
- triaxiality
- dual-phase steel
- continuum damage mechanics
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ductile damage is the progressive loss of load-carrying capacity in metals caused by void initiation, growth and coalescence, leading to fracture. Voids initiate at deformation localization around inhomogeneities. In some models, damage growth is fully coupled with plasticity and hardening. [^R0017][^R0095]

# Key facts

### Failure mechanisms
- Dual-phase steels can fail by ductile failure in ferrite, brittle fracture in martensite and interface debonding, and the martensite fraction sets the dominant mode. [^R0017]
- Ductile failure by void nucleation, growth and coalescence is the dominant mode in dual-phase steels under high triaxiality. [^R0017]
- Voids initiate at deformation localization around inhomogeneities, then grow and coalesce, leading to ductile damage and fracture. [^R0017]

### Effect of stress state
- Higher triaxiality reduces the failure strain in DP steel as voids grow. [^R0017]

### Modelling
- The model is a fully coupled approach combining ductile damage, mixed nonlinear hardening and anisotropic plasticity within continuum damage mechanics. [^R0095]
- Damage controls fracture in the proposed model. [^R0095]
- Damage is sensitive to small changes of the yield surface because of strong interactions between hardening and damage. [^R0095][^R0095]
- Ductile damage parameters are calibrated using notched tensile tests with notch radii of 5, 10 and 20 mm and simple shear tests to cover various stress triaxiality ratios. [^R0095]

# Practical guidance
- Calibrate ductile damage parameters with notched tensile tests (notch radii 5, 10 and 20 mm) and simple shear tests so that a range of stress triaxiality ratios is covered. [^R0095]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [martensite volume fraction](/hardening_microstructure/martensite-volume-fraction.md)
- [interphase localization](/formability_failure/interphase-localization.md)
- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [mixed hardening](/hardening_microstructure/mixed-hardening.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 29, 69, 74
[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 1, 2, 3
