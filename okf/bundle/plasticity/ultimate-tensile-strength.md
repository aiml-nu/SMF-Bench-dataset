---
type: Property
title: ultimate tensile strength
description: Ultimate tensile strength is the peak engineering stress a material sustains in a tensile test, used as a strength input in forming, bending and shearing force estimates.
tags:
- tensile strength
- mechanical properties
- stress-strain
- necking
- forming force
- high temperature
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ultimate tensile strength (UTS) is the maximum engineering stress a material sustains in tension, reached at maximum load in a tensile test. It marks the peak of the engineering stress-strain curve, after which necking starts and the specimen moves toward failure. [^R0151][^R0485]

# Key facts

### Definition and measurement
- UTS is the peak of the engineering stress-strain curve, after which the specimen necks and fails. [^R0151]
- UTS equals the maximum force divided by the original cross-sectional area. [^R0403]

### Use in forming force estimates
- UTS is used together with yield strength to estimate stretch forming force. [^R0151]
- UTS is used with bend length and thickness to estimate bending force. [^R0151]
- Shearing force estimates use UTS as the strength input. [^R0151]
- In the perfectly plastic model, the yield level may be taken as Y or UTS. [^R0151]

### Example values
- S960MC ultimate strength was about 1144 MPa at room temperature and about 41 MPa at 900 °C. [^R0212]
- S1100 ultimate strength was about 1135 MPa at room temperature and about 43 MPa at 900 °C. [^R0212]
- The worked bending example used a UTS of 455 MPa for the aluminum alloy. [^R0403]

### Temperature dependence
- UTS falls sharply with temperature in the reported tests. [^R0212]

# Equations
- $\sigma_{UTS}=\frac{F_{max}}{A_o}$, where $\sigma_{UTS}$ is the ultimate tensile strength, $F_{max}$ is the maximum tensile force, and $A_o$ is the original cross-sectional area. [^R0403]

# Practical guidance
- UTS may be used as an alternative yield level in simple perfectly plastic models. [^R0151]

# Related concepts

- [tensile test](/testing_characterisation/tensile-test.md)
- [necking](/formability_failure/necking.md)
- [yield strength](/plasticity/yield-strength.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [bending force requirement](/tooling_equipment/bending-force-requirement.md)
- [shearing force](/tooling_equipment/shearing-force.md)
- [perfectly plastic material model](/plasticity/perfectly-plastic-material-model.md)
- [tensile test at elevated temperature](/testing_characterisation/tensile-test-at-elevated-temperature.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [bending](/plasticity/bending.md)
- [formability](/formability_failure/formability.md)
- [toughness](/plasticity/toughness.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 20, 22, 27, 30, 38, 43
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 47, 58
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 47, 294
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 7
