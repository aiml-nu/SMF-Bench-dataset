---
type: Property
title: elastic limit
description: The elastic limit is the maximum stress a material can carry without permanent deformation after unloading, and it can change with temperature and cyclic loading.
tags:
- elastic limit
- yield
- kinematic hardening
- cyclic softening
- 316 stainless steel
- stress-strain
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The elastic limit is the maximum stress that can be applied without causing permanent deformation once the load is removed [^R0376]. In the notes it also appears as the assumed stress and strain at the end of linear elastic behaviour, used as the yield limit when estimating kinematic hardening parameters from stress-strain curves [^R0364].

# Key facts

### Values for 316 SS weld
- At 22 oC, the assumed elastic limit stress of the 316 SS weld was 371.08 MPa, at a strain of 0.2918% [^R0364].
- At 300 oC, the assumed elastic limit stress of the 316 SS weld was 320.85 MPa, at a strain of 0.2572% [^R0364].

### Cyclic behaviour
- In fatigue tests on the 316 SS weld, the elastic limit stress decreased from about 280 MPa at room temperature (first cycle) to about 250 MPa after 3N/4 cycles, showing cyclic softening of the elastic limit [^R0364][^R0364].
- The 300 oC in-air and PWR water cases had lower elastic limit stresses than the room temperature case [^R0364].
- Test method and temperature have a significant effect on the cyclic elastic limit stress history of the 316 SS weld [^R0364].

# Equations
None given in the notes.

# Practical guidance
None given in the notes.

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [offset yield stress](/testing_characterisation/offset-yield-stress.md)
- [cyclic hardening and softening](/hardening_microstructure/cyclic-hardening-and-softening.md)
- [proportional limit](/plasticity/proportional-limit.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 70, 81, 83
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1
