---
type: Operation
title: incremental formulation
description: Solution strategy splitting deformation into small increments with an elastic predictor and plastic corrector, linearised and solved by Newton-Raphson.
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

Solution strategy splitting deformation into small increments with an elastic predictor and plastic corrector, linearised and solved by Newton-Raphson.

# Key facts

- For time-dependent plastic problems the displacement is split into increments and each increment is solved by writing the constitutive law in incremental strain form, forming the virtual work equation at the new configuration and solving iteratively with Newton-Raphson.[^R0552]
- In the elastic-to-plastic transition case, the increment is split into an elastic subincrement alpha times the total increment and an elastoplastic subincrement of (1 - alpha) times the total increment, where alpha is the root of f(sigma + alpha dsigma_e)=0 between 0 and 1.[^R0552]
- Incremental formulations are limited to first-order accuracy in time increment, which restricts accuracy for complex constitutive laws and evolving domains.[^R0552]

# Equations

- $\Delta\varepsilon = \Delta\varepsilon^e + \Delta\varepsilon^p$ — Strain increment split into elastic and plastic parts[^R0552]
- $\Delta\varepsilon^p = \Delta\lambda^p \frac{\partial f}{\partial\sigma}$ — Associated flow rule for plastic strain increment; dlambda nonnegative plastic multiplier, f yield function[^R0552]

# Related concepts

- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)
- [elastoplastic approximation](/plasticity/elastoplastic-approximation.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10, 11, 12
