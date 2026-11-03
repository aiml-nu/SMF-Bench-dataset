---
type: Model
title: rigid-plastic approximation
description: Flow formulation idealisation that neglects elastic strains, valid because elastic strains are roughly 0.2 to 0.5% while plastic strains often exceed 10%.
tags: []
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow formulation idealisation that neglects elastic strains, valid because elastic strains are roughly 0.2 to 0.5% while plastic strains often exceed 10%.

# Key facts

- The rigid-plastic (or rigid-viscoplastic) approximation neglects elasticity, based on elastic strains of about 0.2 to 0.5% compared with irreversible strains often greater than 10%.[^R0552]
- The rigid-plastic flow rule makes the deviatoric stress indeterminate (zero over zero) as strain rate goes to zero, which is removed by regularisation such as s = (2/3) sigma0 * (strain rate)/sqrt(strain rate squared + reference rate squared).[^R0552]
- Rigid-plastic or viscoplastic formulations are cheaper and more stable per step because the constitutive law is explicit and needs no element-level iteration, allowing larger steps.[^R0552]

# Equations

- $s = \frac{2}{3}\frac{\sigma_0}{\sqrt{\dot{\bar\varepsilon}^2+\dot{\bar\varepsilon}_0^2}}\dot{\varepsilon}$ — Regularised Von Mises flow rule; s deviatoric stress, sigma0 flow stress, strain rate equivalent, reference rate below which stress vanishes[^R0552]

# Related concepts

- [elastoplastic approximation](/plasticity/elastoplastic-approximation.md)
- [flow formulation](/process_design_simulation/flow-formulation.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9
