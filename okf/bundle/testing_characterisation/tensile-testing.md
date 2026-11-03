---
type: Test Method
title: tensile testing
description: Uniaxial tensile test at room temperature (ISO 6892-1) that gives strength, ductility, elastic properties and flow curve data from a force-extension record.
tags:
- tensile testing
- flow curve
- necking
- ISO 6892-1
- strain rate
- ductility
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tensile testing is a uniaxial tension test that determines strength, ductility and elastic properties of metallic materials from a force-extension record. It is standardised at room temperature in ISO 6892-1, which defines the mechanical properties obtainable at that temperature. Uniform deformation in the test ends with necking, where instability starts. The test provides flow curve data and is used to judge formability from elongation and fracture strain. [^R0504][^R0317]

# Key facts

### Standard and test methods
- ISO 6892-1 specifies the method for tensile testing of metallic materials at room temperature. [^R0504]
- The standard offers two testing speed methods: method A, based on strain rate (including crosshead separation rate), and method B, based on stress rate. [^R0504]
- Method A is strongly recommended because it minimises variation of test rates when determining strain rate sensitive parameters and reduces measurement uncertainty, especially when strain rate sensitivity is unknown. [^R0504]
- The second edition revised method A into A1 (closed loop) and A2 (open loop) and added information on the use of methods A and B. [^R0504]

### Deformation and outputs
- Uniform deformation ends with necking, where instability starts; true stress and strain are computed from load and area during uniform deformation. [^R0317]
- Tensile testing gives flow curve data and workability judgement from elongation and fracture strain. [^R0317]

# Practical guidance
- Use method A (strain rate based) for tensile tests, since it is strongly recommended over method B. [^R0504]

# Related concepts

- [necking](/formability_failure/necking.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [ductility](/formability_failure/ductility.md)
- [true stress](/plasticity/true-stress.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [stress rate](/rate_temperature/stress-rate.md)
- [tensile strength](/plasticity/tensile-strength.md)
- [yield strength](/plasticity/yield-strength.md)
- [percentage elongation after fracture](/formability_failure/percentage-elongation-after-fracture.md)
- [extensometer](/testing_characterisation/extensometer.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 466, 469, 474
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 1, 2
