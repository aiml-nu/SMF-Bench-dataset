---
type: Model
title: teodosiu-hu model
description: Teodosiu-Hu model is a physically based, dislocation-driven strain path dependent hardening model with planar persistent dislocation structures, used here for DP600 and as a decoupling demonstration case.
tags:
- hardening model
- teodosiu hu
- ppds
- bauschinger effect
- strain path change
- dp600
aliases:
- teodosiu hu model
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Teodosiu-Hu model is a physically based, microstructure-driven strain hardening model for sheet metal that describes the evolution of planar persistent dislocation structures (PPDS) and intragranular microstructure. It is a complex, strain path dependent model that reproduces transient hardening after strain-path changes. In the cited work it is the model to which the self-compensation method is applied, with parameters identified for DP600 steel.

# Key facts

### Structure and scope
- The model uses four internal state variables (R, X, S, P) and describes the evolution of planar persistent dislocation structures [^R0288]
- It has 13 material parameters and 7 evolution equations, and describes the Bauschinger effect and work hardening stagnation accurately [^R0302]

### Captured behaviour
- It reproduces stagnation, softening and rapid changes in work hardening rate observed in two-stage sequential rheological tests, which the classical model cannot capture [^R0288]

### Back-stress and strain-path indicator
- The saturation value of back-stress depends on the PPDS strength S and an indicator beta that varies from 0 (orthogonal loading) to 1 (monotonic or reverse loading) [^R0288]

### Use in identification studies
- The self-compensation method is applied to this model and its parameter identification results illustrate the benefits [^R0277]
- The model was used to demonstrate decoupling of isotropic hardening parameter identification [^R0277]
- A self-compensated variant was identified using reverse shear experiments, with the isotropic hardening part kept identical to the earlier identification [^R0277]

### Computational cost and robustness
- Computing time in the static implicit FE code is the same as the Chaboche model, because the equilibrium solution dominates CPU time [^R0288]
- In one cross die simulation the model required about 60 times the CPU time of a classical model and was not robust, reaching only about 42.5 mm punch displacement [^R0302]
- The sources disagree on computing cost: one reports the same CPU time as the Chaboche model in a static implicit FE code, while the other reports about 60 times the CPU time of a classical model in a cross die simulation [^R0288][^R0302]

# Equations
- Strain-path change indicator: $\beta=\frac{S_D}{S}$, where $\beta$ is the indicator (0 for orthogonal loading, 1 for monotonic or reverse loading), $S_D$ is the scalar strength of active slip systems, and $S$ is the norm of the PPDS strength tensor [^R0288]

# Practical guidance
- Expect a high computational cost and limited robustness in full forming simulations compared with classical models, as reported for a cross die case [^R0302]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [self-compensation method for hardening models](/plasticity/self-compensation-method-for-hardening-models.md)
- [isotropic hardening parameter decoupling](/hardening_microstructure/isotropic-hardening-parameter-decoupling.md)
- [planar persistent dislocation structures](/hardening_microstructure/planar-persistent-dislocation-structures.md)
- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [levkovitch model](/hardening_microstructure/levkovitch-model.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 2, 7
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 3, 9, 16, 21
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 135, 139, 142
