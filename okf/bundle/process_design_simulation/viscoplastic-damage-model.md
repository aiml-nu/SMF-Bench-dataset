---
type: Model
title: viscoplastic damage model
description: Constitutive equations coupling viscoplastic flow with plasticity-induced damage, calibrated for AA6082 and used in FE simulation.
tags: []
sources:
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Constitutive equations coupling viscoplastic flow with plasticity-induced damage, calibrated for AA6082 and used in FE simulation.

# Key facts

- A set of viscoplastic damage constitutive equations was developed and calibrated for AA6082, validated against tension and hemispherical punch forming tests.[^R0435]
- The calibrated model predicts viscoplastic flow and damage up to failure with the correct physical scaling, including forming rate dependency of the failure mode.[^R0435]
- The equations are general and can apply to other aluminium alloys if calibrated with appropriate data and if the alloys have no appreciably different deformation mechanisms.[^R0435]

# Related concepts

- [forming rate dependency of failure mode](/formability_failure/forming-rate-dependency-of-failure-mode.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 12
