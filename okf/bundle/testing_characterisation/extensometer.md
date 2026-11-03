---
type: Equipment
title: extensometer
description: A device that measures extension over a defined gauge length during a test, used to derive strain; where it cannot be fitted, strain may instead be inferred from stroke.
tags:
- extensometer
- strain measurement
- gauge length
- calibration
- test equipment
- stroke
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
An extensometer is a device that measures extension over an extensometer gauge length during a test, and its results are referenced to that gauge length. Its class and calibration limit the accuracy of strain-based results. In the PWR primary water fatigue tests it could not be used, so gauge area strain had to be estimated from applied stroke instead.

# Key facts

### Measurement basis
- The extensometer gauge length Le is the initial length over which extension is measured, and strain values are referenced to it [^R0504]
- Device measuring extension over an extensometer gauge length during the test; its class and calibration limit the accuracy of strain-based results [^R0504]

### Calibration
- Extensometer systems are calibrated per ISO 9513, and force measuring systems per ISO 7500-1 [^R0504]

### Limitations in PWR primary water tests
- An extensometer could not be used for the water environment fatigue tests [^R0364]
- Because of this, gauge area strains were estimated from applied stroke [^R0364]

# Equations
- $\varepsilon = \Delta L_e / L_e$, where $\varepsilon$ is strain, $\Delta L_e$ is the extension measured over the extensometer gauge length, and $L_e$ is the initial extensometer gauge length

# Practical guidance
- Calibrate extensometer systems per ISO 9513 and force measuring systems per ISO 7500-1 [^R0504]
- Where an extensometer cannot be used, such as in the water environment fatigue tests, estimate gauge area strain from applied stroke [^R0364]

# Related concepts

- [stroke-strain mapping](/testing_characterisation/stroke-to-strain-mapping.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)
- [proof strength](/plasticity/proof-strength.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 201, 281
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 2, 3
