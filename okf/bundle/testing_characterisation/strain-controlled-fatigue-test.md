---
type: Test Method
title: strain-controlled fatigue test
description: A fatigue test in which strain amplitude is held constant, with cyclic stroke-controlled tests on 508 LAS used to track elastic modulus, elastic limit stress and Chaboche parameters versus cycle number.
tags:
- fatigue
- strain control
- cyclic testing
- 508 LAS
- elastic modulus
- chaboche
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
A strain controlled fatigue test holds the strain amplitude constant while the specimen is cycled. In the source tests on 508 LAS, cyclic stroke-controlled fatigue tests were used to track elastic modulus, elastic limit stress and Chaboche parameters versus cycle number. Over these tests the stroke displacement decreased continuously, indicating a changing specimen response.[^R0364]

# Key facts

### Test durations
- RT-F23 (stroke-controlled, in air at room temperature) ran to a last cycle number of 4493, and ET-F24 (at 300 C in air) ran to 2750 cycles.[^R0364]
- RT-F08 strain control test ran to about 8044 cycles.[^R0364]

### Elastic modulus
- Elastic modulus during RT-F23 cycling was estimated between about 150 and 220 GPa and compared against the T06 tensile modulus.[^R0364]
- Elastic modulus during ET-F24 cycling was estimated between about 190 and 220 GPa and compared against the T08 tensile modulus.[^R0364]

### Elastic limit and yield tracking
- Stress at the elastic limit and at the 0.05% offset yield limit were tracked over cycles and compared with the corresponding tensile test values.[^R0364]

### Stroke behaviour
- In the RT-F08 strain control test the crosshead stroke decreased continuously during the test.[^R0364]
- Strain-controlled test ET-F07 showed the same continuous stroke reduction during strain control.[^R0364]

### Strain measurement in water tests
- For ET-F24, strain in the water test could not be measured with an extensometer, so a stroke-to-strain mapping function was built from in-air data and used to regenerate strain.[^R0364]

# Equations
- Strain amplitude held constant: $\varepsilon_a = \text{const}$, where $\varepsilon_a$ is the strain amplitude per cycle.
- Stroke-to-strain mapping used for ET-F24: $\varepsilon = f(s)$, where $s$ is the crosshead stroke and $f$ is the function fitted to in-air data.

# Practical guidance
- Where an extensometer cannot be used (ET-F24 in water), build a stroke-to-strain mapping from in-air data and use it to regenerate strain.[^R0364]

# Related concepts

- [tensile test](/testing_characterisation/tensile-test.md)
- [nonlinear kinematic hardening](/hardening_microstructure/nonlinear-kinematic-hardening.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [cyclic softening and hardening](/hardening_microstructure/cyclic-softening-and-hardening.md)
- [stroke control fatigue test](/testing_characterisation/stroke-control-fatigue-test.md)
- [cyclic softening](/hardening_microstructure/cyclic-softening.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 166, 167, 172, 183, 184, 188, 190, 244, 245, 261
