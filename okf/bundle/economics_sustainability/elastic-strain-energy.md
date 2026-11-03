---
type: Property
title: elastic strain energy
description: Recoverable energy stored elastically in a deformed material, including the frequency-domain (cycle-averaged) form and its relevance to sheet metal forming springback and dimensional deviations.
tags:
- elastic energy
- strain energy
- springback
- elasticity
- harmonic analysis
- blankholder
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0080
  resource: /references/R0080.md
  title: Advanced Springback Compensation Strategy through elimination of avoidable elastic strain energy
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elastic strain energy is the recoverable energy stored in an elastic material or spring when it is deformed. For linear elasticity with initial stress, the stored energy density combines the initial stress contracted with strain and a stiffness term. In sheet forming, elastic energy stored in the sheet when blankholders close on a mispositioned part adds to dimensional deviation.[^R0077][^R0080][^R0128]

# Key facts

### General definition
- Elastic strain energy is the energy recoverable from elastic materials and springs.[^R0077]
- Elastic strain energy equals the area under the elastic load-deformation curve.[^R0128]
- For uniaxial stress, the energy is stored per unit volume, and lateral strains do not contribute because no forces act in those directions.[^R0128]

### Linear elasticity with initial stress
- The elastic strain energy density is the initial stress contracted with strain plus one half of the elastic stiffness term.[^R0077]
- Non-constant Young's modulus or non-constant initial stress can make the computed strain energy density wrong when the closed form is used.[^R0077]

### Frequency-domain analysis
- In frequency domain analysis only the harmonic part is considered, so constant pre-stress does not contribute to stored energy.[^R0077]
- The stored energy in harmonic analysis is the cycle average of the elastic energy.[^R0077]

### Relevance to sheet metal forming
- Elastic energy induced when closing the blankholders on a part not properly positioned in the die causes further dimensional deviations.[^R0080]
- Eliminating avoidable elastic energy in each operation is a key prerequisite for an effective multistage compensation strategy.[^R0080]

# Equations
- Elastic strain energy density with initial stress: $W_s = \sigma_i:\varepsilon_{el} + \frac{1}{2}(C:\varepsilon_{el}):\varepsilon_{el}$, where $W_s$ is the energy density, $\sigma_i$ the initial stress, $\varepsilon_{el}$ the elastic strain, and $C$ the elasticity tensor.[^R0077]
- Cycle-averaged stored energy in harmonic analysis: $W_h = \frac{1}{4}\,\mathrm{Real}(\sigma:\varepsilon^*)$, where $\sigma$ and $\varepsilon$ are complex amplitudes and $\varepsilon^*$ is the complex conjugate of $\varepsilon$.[^R0077]

# Practical guidance
- Eliminate avoidable elastic energy in each operation before applying a multistage compensation strategy.[^R0080]
- Ensure the part is properly positioned in the die before closing the blankholders, since mispositioning stores elastic energy that causes further dimensional deviation.[^R0080]

# Related concepts

- [damping](/rate_temperature/damping.md)
- [part position](/tooling_equipment/part-position.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [springback](/springback_residual/springback.md)
- [hookes law](/plasticity/hookes-law.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 407, 408
[^R0080]: Advanced Springback Compensation Strategy through elimination of avoidable elastic strain energy (2022), p. 1, 4
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 31
