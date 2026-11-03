---
type: Phenomenon
title: strain path dependency
description: Dependence of sheet metal flow stress on the sequence and history of strain directions, not only on accumulated strain.
tags:
- strain path
- hardening
- flow stress
- anisotropy
- sheet forming
- load reversal
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain path dependency describes how the flow stress of sheet metal depends on the history of the strain path, including load reversals and orthogonal strain path changes, rather than on accumulated strain alone. Classical isotropic hardening models ignore this effect. The sensitivity was assessed in cross die simulations with several material models.

# Key facts

### Modelling limitations
- Classical isotropic hardening models describe flow stress as a function of accumulated strain only, so they cannot capture strain path sensitivity. [^R0302]

### Study scope
- Strain path sensitivity is typically studied with load reversals and orthogonal two-stage strain path changes. [^R0302]
- Continuous strain path changes were largely unexplored in the literature reviewed. [^R0302]

### Cross die simulation results
- Strain path dependent models (Teodosiu & Hu and Levkovitch) predict a sharp stress increase on orthogonal strain path change. [^R0302]
- The combined isotropic/kinematic model predicts lower stress than proportional loading. [^R0302]
- A strain path change indicator showed that for DC06 in the cross die, a full strain path dependent model is required, mainly because of the strain path change in the draw-in region. [^R0302]

### Material sensitivity
- DC06 was the most strain path sensitive material tested. [^R0302]
- H340LAD was moderately sensitive. [^R0302]
- AA5182 showed limited sensitivity. [^R0302]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [cross-hardening effect](/plasticity/cross-hardening-effect.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [work hardening stagnation](/hardening_microstructure/work-hardening-stagnation.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [orthogonal strain path change](/plasticity/orthogonal-strain-path-change.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 21, 23, 29, 35, 125, 128, 132, 134, 136, 142
