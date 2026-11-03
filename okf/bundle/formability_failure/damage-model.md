---
type: Model
title: damage model
description: 'Damage model: a framework of void nucleation, growth and coalescence used to predict fracture, including a phenomenological hot-forming damage law that reduces flow stress.'
tags:
- damage
- fracture
- void growth
- hot forming
- failure criteria
- crash
sources:
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Damage models describe void nucleation, growth and coalescence, and these stages are integrated into failure criteria for predicting fracture in forming and crash. In hot forming, a phenomenological damage evolution law couples damage to temperature, strain and strain rate, and damage reduces the flow stress. Damage-based approaches are more general than many forming limit curve based incremental models.

# Key facts

### Damage state and failure
- Damage is an area fraction of damaged material, defined from an effective cavity size and cavity spacing [^R0435]
- Failure is assumed when damage reaches 0.7 for AA6082 [^R0435]

### Stages of damage evolution
- Damage evolution in metals involves three phases: nucleation of voids, growth under loading, and coalescence (internal necking and shearing) [^R0353]

### Hot forming behaviour
- Damage softening dominates the later stages of hot deformation and reduces the flow stress, making it the most critical stage for predicting hot formability [^R0435]
- Damage accumulates faster at higher temperature because the damage evolution coefficients use Arrhenius-type temperature dependence [^R0435]

### Applicability
- Damage-based models are more general than many forming limit curve based incremental models [^R0353]
- They are more suitable for crash applications where fracture follows localized necking [^R0353]

# Equations
- Rate of damage fraction: $\dot{f}_d = D_1 f_d^{d_1} \dot{\varepsilon}_p^{d_2} + D_2 \dot{\varepsilon}_p^{d_3} \cosh(D_3 \varepsilon_p)$, where $f_d$ is damage fraction, $D_1$ and $D_2$ are temperature-dependent coefficients, $D_3$, $d_1$, $d_2$, $d_3$ are material constants, $\varepsilon_p$ is plastic strain and $\dot{\varepsilon}_p$ is plastic strain rate [^R0435]
- Arrhenius temperature dependence of $D_1$: $D_1 = D_{10}\exp(Q_{D1}/R_g T)$, where $Q_{D1}$ is activation energy, $R_g$ is the gas constant and $T$ is absolute temperature [^R0435]

# Related concepts

- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [formability](/formability_failure/formability.md)

[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 8, 9
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 7
