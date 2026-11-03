---
type: Property
title: offset yield stress
description: Offset yield stress is the stress at a specified small plastic offset strain, used as the yield reference in cyclic and tensile characterization.
tags:
- yield stress
- offset strain
- plasticity
- cyclic loading
- kinematic hardening
- stainless steel
sources:
- id: R0102
  resource: /references/R0102.md
  title: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Offset yield stress is the stress at which a specified small plastic offset strain is reached on the stress-strain curve, used to define yield. Common offsets compared in the notes are 0.05%, 0.1% and 0.2%. The chosen offset affects the reported value and the yield reference used in parameter estimation.

# Key facts

### Definitions and offset choice
- Yield stress is defined at a small offset plastic strain; for 304 stainless steel the analytical offset is about 10 microstrain, with experimental values usually between 5 and 10 microstrain [^R0102][^R0102]
- A smaller offset plastic strain of 3.5 microstrain is used for detecting the reverse yield point so that it does not exceed the actual yield surface in the preloading direction [^R0102]
- The 0.2% offset yield line may fall outside the cyclic stress-strain curve of a fatigue test, so a 0.05% offset is used to define yield stress for kinematic hardening estimation [^R0364]

### Reported values
- 508 LAS, 0.5% strain amplitude symmetric fatigue test: the 0.05% offset stress is about 283.5 MPa at 0.197% strain, the 0.2% offset stress about 377.9 MPa, and the tensile curve reaches 420 MPa at 0.397% strain [^R0364]
- 316 SS weld tensile specimen T03 at 22 oC: 0.05% offset 414.56 MPa, 0.1% offset 424.39 MPa, 0.2% offset 431.2 MPa [^R0364]
- Same specimen at 300 oC: 0.05% offset 345.8 MPa, 0.1% offset 350.43 MPa, 0.2% offset 355.96 MPa [^R0364]
- Larger offset strain definitions give higher offset yield stress for the 316 SS weld, with the 0.2% value exceeding the 0.05% value at both temperatures [^R0364]

### Temperature
- Elastic modulus of the 316 SS weld tensile test was 130.66 GPa at 300 oC versus 131.93 GPa at room temperature, a small decrease with temperature [^R0364]

# Equations
- Offset yield stress: $\sigma_y(\varepsilon_{p,\text{off}})$ where $\sigma_y$ is the stress at which the plastic offset strain $\varepsilon_{p,\text{off}}$ (e.g. 0.05%, 0.1%, 0.2%, or 10 microstrain for 304 analytical) is reached [^R0102][^R0364]

# Practical guidance
- Use a 0.05% offset rather than 0.2% when the 0.2% offset line falls outside the cyclic stress-strain curve of a fatigue test, for kinematic hardening parameter estimation [^R0364]
- Use a smaller offset (3.5 microstrain) for reverse yield point detection so it does not exceed the actual yield surface in the preloading direction [^R0102]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [apparent yield surface](/testing_characterisation/apparent-yield-surface.md)
- [probing path](/testing_characterisation/probing-path.md)
- [elastic limit stress](/plasticity/elastic-limit-stress.md)
- [cyclic plasticity model](/plasticity/cyclic-plasticity-model.md)
- [elastic limit](/plasticity/elastic-limit.md)
- [thermal strain](/rate_temperature/thermal-strain.md)

[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 4
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 22, 23, 70, 71
