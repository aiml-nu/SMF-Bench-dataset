---
type: Model
title: elastoplastic approximation
description: Formulation that splits total strain rate into elastic and plastic parts; needed to predict springback and residual stresses but more complex to implement.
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

Formulation that splits total strain rate into elastic and plastic parts; needed to predict springback and residual stresses but more complex to implement.

# Key facts

- The elastoplastic approximation adds the elastic strain rate to the plastic strain rate and is required when elastic effects matter, such as springback after deep drawing, residual stresses after cold forming, and skin-pass in sheet rolling.[^R0552]
- For large rotations a Jaumann (corotational) stress rate is needed to satisfy objectivity; it is the most often used choice for isotropic solids.[^R0552]

# Equations

- $\dot{\varepsilon} = \dot{\varepsilon}^e + \dot{\varepsilon}^p$ — Total strain rate equals elastic plus plastic (or viscoplastic) strain rates[^R0552]
- $\overset{J}{\sigma} = \dot{\sigma} + \omega\sigma - \sigma\omega$ — Jaumann stress rate with spin tensor omega[^R0552]

# Related concepts

- [springback](/springback_residual/springback.md)
- [residual stress](/springback_residual/residual-stress.md)
- [rigid-plastic approximation](/plasticity/rigid-plastic-approximation.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9, 10
