---
type: Model
title: equivalent-plastic stress strain curve
description: Flow curve relating equivalent stress to equivalent plastic strain, used to describe plastic behaviour of a material independent of stress state; it can be measured in a standard tensile test if the specimen is uniaxially stressed.
tags: []
sources:
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow curve relating equivalent stress to equivalent plastic strain, used to describe plastic behaviour of a material independent of stress state; it can be measured in a standard tensile test if the specimen is uniaxially stressed.

# Key facts

- The equivalent-plastic stress strain curve can be measured from a standard tensile test provided the specimen is in a uniaxial stress state.[^R0072]
- Before necking, true stress and true strain in tension are defined as force over current area and natural log of current length over original length, whereas engineering quantities use original area and original length.[^R0072]

# Equations

- $\sigma=F/A,\quad \varepsilon=\ln(L/L_0)$ — True stress (F force, A current area) and true strain (L current gauge length, L0 original length)[^R0072]
- $s=F/A_0,\quad e=\delta/L_0$ — Engineering stress (A0 original area) and engineering strain (delta elongation)[^R0072]

# Related concepts

- [equivalent stress](/plasticity/equivalent-stress.md)
- [equivalent plastic strain](/plasticity/equivalent-plastic-strain.md)
- [necking](/formability_failure/necking.md)
- [true stress-strain curve](/hardening_microstructure/true-stress-strain-curve.md)

[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 2
