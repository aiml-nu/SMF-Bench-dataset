---
type: Operation
title: isotropic hardening parameter decoupling
description: A modelling approach that separates identification of the isotropic hardening component of a complex hardening model from the remaining parameters, so isotropic hardening values can be reused unchanged.
tags:
- isotropic hardening
- parameter identification
- hardening models
- decoupling
- strain-path change
- monotonic loading
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Isotropic hardening parameter decoupling is a modelling approach that separates the identification of the isotropic hardening component of an arbitrary, more complex hardening model from its remaining parameters. A rate equation describes the evolution of a newly introduced scalar variable, which allows the approach to extend to a wide family of hardening models. Because of this separation, isotropic hardening values for a material can be reused without change. [^R0277]

# Key facts

### Parameter identification
- The approach decouples parameter identification of the isotropic hardening component of a more complex hardening model. [^R0277]
- Available isotropic hardening parameters for a material can be used in a more complex model without change, or the isotropic part can be identified independently from monotonic tests. [^R0277]
- Because of the decoupling, fewer parameters need to be identified from strain-path change experiments. [^R0277]

### Model predictions
- The predictions of the complete model and of its isotropic hardening part are rigorously identical under any monotonic loading condition. [^R0277]

### Scope of extension
- The authors state the approach can be generalized to anisotropic and rate-dependent materials. This was claimed but not demonstrated in the excerpt. [^R0277]

# Equations
No equations are given in the source notes.

# Practical guidance
- Identify the isotropic hardening part independently from monotonic tests, or reuse existing isotropic hardening parameters unchanged in the more complex model. [^R0277]
- Expect fewer parameters to be identified from strain-path change experiments because of the decoupling. [^R0277]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [reverse shear test](/testing_characterisation/reverse-shear-test.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 7
