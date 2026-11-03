---
type: Model
title: forming limit stress curve
description: A forming limit concept that expresses the fracture limit as a curve of principal stresses rather than principal strains, aimed at reduced strain-path dependence.
tags:
- forming limit
- stress space
- strain path
- fracture
- high strength steel
- sheet metal
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The forming limit stress curve (FLSC) is a limit of stress states at fracture, used as an alternative to the strain-based forming limit curve. It expresses the forming limit in principal stresses instead of strains and is intended to be less dependent on strain path. It is particularly considered for non-linear strain paths and bending-dominated forming of high strength steels. It can be obtained by mapping strain-space forming limits to stress space with phenomenological models.[^R0055][^R0290]

# Key facts

### Motivation
- The forming limit curve is less suitable for non-linear strain paths and bending-dominated processes of high strength multiphase steels, while stress limit criteria are less sensitive to non-linear strain paths.[^R0055]

### Derivation
- Stress limit states can be derived by running technological tests (free bending, stretch-bending, hole expansion) and rebuilding them in forming simulation to obtain stresses at the fracture location.[^R0055]
- FLSC curves for TRIP800 were derived from Nakajima and Marciniak tests and plotted in the sigma1-sigma2 plane.[^R0060]
- Forming limit stress curves with the Voce hardening law were computed for TRIP800 as an alternative to the Hollomon fit.[^R0060]

### Path independence and limitations
- The FLSC was proposed as theoretically strain-path independent, but it does not distinguish continuous from discontinuous loading and is hard to validate experimentally.[^R0290]
- Yoshida and Kuwabara found that path independence of the FLSC depends on strain hardening during the second loading.[^R0290]

# Practical guidance
- Yoshida and Kuwabara recommended a 10 % safety margin when applying the FLSC.[^R0290]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [stretch bending](/formability_failure/stretch-bending.md)
- [hole expansion test](/testing_characterisation/hole-expansion-test.md)
- [free bending test](/testing_characterisation/free-bending-test.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [strain path](/formability_failure/strain-path.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 87
[^R0060]: Sheet failure prediction during forming of advanced high strength steels (2012), p. 4, 5
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 3
