---
type: Model
title: burzynski yield condition
description: A three-parameter yield condition in which the yield limit depends linearly on hydrostatic stress, generalising Huber-Mises, Drucker-Prager and paraboloid forms; used to model pressure-sensitive yielding and strength differential effect.
tags: []
sources:
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A three-parameter yield condition in which the yield limit depends linearly on hydrostatic stress, generalising Huber-Mises, Drucker-Prager and paraboloid forms; used to model pressure-sensitive yielding and strength differential effect.

# Key facts

- The Burzynski yield condition was proposed in 1928/1929 and is a rotationally symmetric yield surface in principal stress space that depends on hydrostatic stress and effective stress.[^R0049]
- The general Burzynski condition reduces to the Huber-Mises cylinder when the tension and compression yield stresses are equal and the shear yield stress equals the tensile yield stress divided by the square root of three.[^R0049]
- Depending on the relation between shear and uniaxial yield stresses, the condition gives a circular cone (Drucker-Prager type), a paraboloid (Burzynski-Torre), a cylinder, or an ellipsoid/hyperboloid.[^R0049]
- Unlike empirical criteria, the paraboloid Burzynski model was implemented for the first time in an integration algorithm and finite element code in this work.[^R0049]

# Equations

- $\left(\frac{\sigma_C}{\sigma_T}\right)=k$ — strength differential factor k, ratio of compressive to tensile uniaxial yield stress[^R0049]

# Related concepts

- [strength differential effect](/plasticity/strength-differential-effect.md)
- [pressure sensitive yielding](/plasticity/pressure-sensitive-yielding.md)
- [huber mises yield criterion](/plasticity/huber-mises-yield-criterion.md)
- [paraboloid yield surface](/plasticity/paraboloid-yield-surface.md)

[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 1, 2, 3, 4
