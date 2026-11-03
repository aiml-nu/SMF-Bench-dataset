---
type: Property
title: elastic limit stress
description: Elastic limit stress is the stress at an assumed elastic limit strain, used as the yield stress for the isotropic hardening component of a cyclic plasticity model.
tags:
- elastic limit
- yield stress
- isotropic hardening
- cyclic plasticity
- 508 LAS
- fatigue
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elastic limit stress is the stress at which the elastic limit is defined on a tensile or cyclic stress-strain curve, taken at an assumed elastic limit strain. It serves as the cyclic yield stress for the isotropic hardening component of the model and can be used as the yield stress in finite element models of isotropic hardening.

# Key facts
- The elastic limit strain is assumed from engineering judgment after inspecting overlapped equivalent monotonic curves and is held fixed over the fatigue life while other parameters evolve [^R0364].
- Upward and downward elastic moduli are found by linear least squares on the elastic portions and then averaged to give the cycle elastic modulus [^R0364].

### Values for 508 LAS base metal
- Tensile tests at 22 C: assumed elastic limit stress about 424 MPa at 0.2044% strain [^R0364].
- Tensile tests at 300 C: assumed elastic limit stress about 391 MPa [^R0364].
- Cyclic tests at room temperature: elastic limit stress fell to about 280-315 MPa over cycles [^R0364].
- Cyclic tests at 300 C in air and in PWR water: elastic limit stress stayed near 296-320 MPa [^R0364].

### Use in models
- Elastic limit stresses can be used as the yield stress in an FE code to model isotropic hardening, while the matching kinematic parameters must be used for kinematic hardening [^R0364].

# Equations
- Elastic limit stress is the stress $\sigma_{el}$ at the assumed elastic limit strain $\varepsilon_{el}$ on the stress-strain curve; $\varepsilon_{el}$ is set by engineering judgment and held fixed over life [^R0364].
- Cycle elastic modulus $E = \tfrac{1}{2}(E_{up}+E_{down})$, where $E_{up}$ and $E_{down}$ are the upward and downward elastic moduli from linear least squares [^R0364].

# Practical guidance
- Use the elastic limit stress as the yield stress for isotropic hardening in FE models, and use the matching kinematic parameters when modelling kinematic hardening [^R0364].

# Related concepts

- [elastic modulus](/plasticity/elastic-modulus.md)
- [offset yield stress](/testing_characterisation/offset-yield-stress.md)
- [cyclic plasticity model](/plasticity/cyclic-plasticity-model.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [yield stress](/plasticity/yield-stress.md)
- [cyclic hardening](/hardening_microstructure/cyclic-hardening.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 22, 45, 59, 62
