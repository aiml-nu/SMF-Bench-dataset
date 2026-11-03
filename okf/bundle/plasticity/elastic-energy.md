---
type: Model
title: elastic energy
description: Strain energy density of a linear elastic body split into volumetric and deviatoric parts, expressed in principal stresses.
tags: []
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strain energy density of a linear elastic body split into volumetric and deviatoric parts, expressed in principal stresses.

# Key facts

- The elastic energy density equals one half the stress tensor contracted with the strain tensor, and splits into a volumetric part and a distortional (deviatoric) part.[^R0038]
- In principal stresses the total elastic energy density is written with the elastic modulus E and Poisson ratio upsilon, and the distortional energy is proportional to the sum of squared differences of principal stresses divided by shear modulus G.[^R0038]

# Equations

- $w = \frac{1}{2E}\left(\lambda_1^2+\lambda_2^2+\lambda_3^2-2\upsilon(\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3)\right)$ — Elastic strain energy density in principal stresses; E is Young's modulus, upsilon Poisson's ratio, lambda_i principal stresses.[^R0038]
- $w_f = \frac{1}{12G}\left((\lambda_1-\lambda_2)^2+(\lambda_2-\lambda_3)^2+(\lambda_3-\lambda_1)^2\right)$ — Distortional (shape change) elastic energy density; G is shear modulus.[^R0038]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)

[^R0038]: Slides on Yield Criteria (2018), p. 11, 12
