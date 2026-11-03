---
type: Operation
title: parameter identification
description: Parameter identification is the inverse fitting of material model constants to experimental test data, typically by minimising the mismatch between simulated and measured curves.
tags:
- parameter identification
- hardening models
- inverse optimisation
- material modelling
- calibration
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Parameter identification determines the constants of a material model from experimental test data. It is an inverse optimisation in which model parameters are adjusted to minimise the gap between simulated and experimental stress-strain and work hardening curves [^R0294]. Adding a new hardening model usually means all its parameters must be identified from scratch [^R0277].

# Key facts

### Dependence on the model and procedure
- When a hardening model is changed, for example by adding a backstress variable, existing isotropic hardening parameters cannot be reused [^R0277].
- Differences between hardening models in monotonic loading predictions arise mainly from their parameter identification procedure rather than from mathematical superiority of the model [^R0277].

### Procedure and objective function
- An objective function combining stress values and work hardening rate is minimised, which improves identification accuracy over stress-only fitting [^R0294].
- Decoupling identification of isotropic hardening parameters from the other parameters greatly simplifies the procedure [^R0277].
- Decoupling isotropic and remaining parameters into two sequential identification steps avoids interference and loss of accuracy [^R0294].

# Practical guidance
- Identify isotropic hardening parameters separately, in a first step, before identifying the remaining parameters [^R0277][^R0294].
- Use an objective function that combines stress values with work hardening rate rather than stress alone [^R0294].
- For self-compensated models, a modified fitting procedure is proposed so that monotonic predictions are consistent [^R0277].

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [self-compensated model](/hardening_microstructure/self-compensated-model.md)
- [hardening model](/hardening_microstructure/hardening-model.md)
- [combined hardening](/hardening_microstructure/combined-hardening.md)
- [swift-voce isotropic hardening](/hardening_microstructure/swift-voce-isotropic-hardening.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1, 6
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 5, 8
