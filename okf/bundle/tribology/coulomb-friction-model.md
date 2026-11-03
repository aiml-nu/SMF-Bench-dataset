---
type: Model
title: coulomb friction model
description: The Coulomb friction model is the simplest and most widely used friction law, relating friction force or shear stress linearly to normal load through a constant coefficient, independent of velocity.
tags:
- friction
- coulomb
- coefficient of friction
- contact pressure
- sheet forming
- fe simulation
aliases:
- Coulomb friction model
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Coulomb friction model is the simplest static friction model, in which the friction force is proportional to the normal load and independent of velocity. It is the most commonly used friction model in metal forming and is based on classic laws. It is undefined at zero sliding speed and does not always represent friction behaviour in a contact well [^R0025][^R0029].

# Key facts

### Formulation and validity
- Friction force equals the friction coefficient times the normal load, and friction is not defined at zero velocity [^R0025].
- Friction force is bounded by the coefficient of friction times the normal reaction force [^R0397].
- Coulomb friction is appropriate when mean normal stress is less than or about equal to the workpiece flow stress, as in rolling, wire drawing and sheet forming [^R0317].
- The Coulomb model fails at high contact pressure, such as closed-die forging and extrusion, where pressure can be many times the flow stress [^R0317].
- Coulomb and Stribeck models have undetermined friction at zero sliding speed, causing problems at motion start and reversal; sign functions or tanh replacements are used but poorly represent small displacements [^R0029].

### Limitations in forming simulation
- The model uses a single constant friction coefficient and cannot account for variations of contact conditions in time and location during forming [^R0470].
- It does not include pressure, punch speed or lubricant type, yet most FE metal forming simulations still use it [^R0470].
- Accuracy depends on drawing depth and blankholder force [^R0475]; at low drawing depth another study reported a different model agreeing better, while at high drawing depth the Coulomb model agreed better [^R0475].
- With a higher constant coefficient, the Coulomb model produced higher punch forces at identical blankholder forces; at high blankholder force a lower constant coefficient (0.06) agreed better with experiments, consistent with higher contact pressure lowering the effective coefficient [^R0475].
- A mixed lubrication model increased simulation time by about 50% in the top-hat case and about 55% in the cross-die case compared with a Coulomb model [^R0470].
- The Coulomb model was used in all FE analyses of one thesis [^R0397].

### Contrast with velocity-dependent models
- A Stribeck-type model adds viscous loss and velocity dependence, with friction decreasing as velocity increases at low speeds [^R0025].

# Equations
- $F = \mu P$, where $F$ is the Coulomb friction force, $\mu$ is the friction coefficient and $P$ is the normal load [^R0025].
- $\tau = \mu \sigma_n$, where $\tau$ is the friction shear stress, $\mu$ is the Coulomb coefficient and $\sigma_n$ is the contact pressure (magnitude of mean normal stress) [^R0317].
- $F_f \le \mu F_N$, where $F_f$ is the friction force, $\mu$ is the coefficient of friction and $F_N$ is the normal reaction force [^R0397].

# Practical guidance
- Use the Coulomb model where contact pressure stays at or below the workpiece flow stress, such as sheet forming [^R0317].
- Be aware that a constant coefficient may need adjustment at high blankholder force, where a lower effective coefficient matched experiments better [^R0475].

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [stick-slip phenomenon](/tribology/stick-slip-phenomenon.md)
- [friction](/tribology/friction.md)
- [stribeck friction model](/tribology/stribeck-friction-model.md)
- [microslip](/tribology/microslip.md)
- [Tresca friction model](/tribology/tresca-friction-model.md)
- [contact pressure](/tribology/contact-pressure.md)
- [springback](/springback_residual/springback.md)
- [multi-factor friction model](/process_design_simulation/multi-factor-friction-model.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 31
[^R0029]: Interface modeling: friction and wear (2009), p. 24, 25
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 152, 153
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 14
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 1, 13, 15
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 2, 9
