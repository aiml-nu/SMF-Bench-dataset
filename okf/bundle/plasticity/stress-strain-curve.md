---
type: Model
title: stress strain curve
description: A stress-strain curve plots stress against strain from a uniaxial tension (pull) test and gives a material's basic mechanical properties such as elastic slope, yield, ultimate strength and elongation.
tags:
- stress-strain
- tensile test
- yield stress
- ultimate stress
- elongation
- material properties
aliases:
- stress-strain curve
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0368
  resource: /references/R0368.md
  title: Concept of Strain Hardening and Effects of Mechanical Working
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A stress-strain curve is a plot of stress against strain obtained from a uniaxial pull (tension) test. It describes how a material behaves under load and gives its basic mechanical properties. Designers and metallurgists use it to plan mechanical working and to predict plastic deformation.[^R0038][^R0376][^R0368]

# Key facts

### Curve features
- The curve of a ductile material shows an elastic slope E, a yield stress sigma_y, an ultimate stress sigma_u, and a necking region after the ultimate stress where the cross-section locally reduces.[^R0038]
- Hooke's law describes the elastic behaviour of a bar under uniaxial extension, up to the yield point.[^R0376]
- Metals without a definite yield point are assigned a yield stress defined as the stress producing 0.2% permanent elongation.[^R0490]

### Stress and strain definitions
- Engineering stress is the force divided by the original cross-sectional area; engineering strain is the change in length divided by the original length.[^R0038]
- Total elongation is the increase in gauge length divided by the original gauge length, normally expressed as a percentage.[^R0490]
- Elongation measured on 2 in. specimens is larger than on 8 in. specimens of the same material because the measured permanent elongation includes extra elongation at the neck.[^R0490]

### Formability
- A formable material has a large difference between yield and ultimate tensile stress and a large elongation.[^R0490]
- Materials with extremely high yield and tensile stress and near-zero elongation are difficult or impossible to form.[^R0490]

# Equations
- $\sigma = \frac{F}{A_0}$: engineering stress, where $\sigma$ is engineering stress, $F$ is the applied force and $A_0$ is the original cross-sectional area.[^R0038]
- $\varepsilon = \frac{\Delta l}{l_0}$: engineering strain, where $\varepsilon$ is engineering strain, $\Delta l$ is the change in length and $l_0$ is the original gauge length.[^R0038]

# Practical guidance
- The stress-strain relationship should be used to understand mechanical working and to predict plastic deformation.[^R0368]
- Sheet metal should have a large gap between yield and ultimate stress and large elongation to be formable.[^R0490]

# Related concepts

- [yield strength](/plasticity/yield-strength.md)
- [yielding](/plasticity/yielding.md)
- [necking](/formability_failure/necking.md)
- [tangential stress criterion](/plasticity/tangential-stress-criterion.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)
- [proportional limit](/plasticity/proportional-limit.md)
- [elastic limit](/plasticity/elastic-limit.md)
- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)
- [elongation](/plasticity/elongation.md)
- [formability](/formability_failure/formability.md)

[^R0038]: Slides on Yield Criteria (2018), p. 3
[^R0368]: Concept of Strain Hardening and Effects of Mechanical Working (), p. 4
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1
[^R0490]: Roll Forming Handbook (2005), p. 170, 171
