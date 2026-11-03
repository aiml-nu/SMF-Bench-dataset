---
type: Model
title: elastoplasticity
description: Constitutive framework in which strain splits into recoverable elastic and permanent plastic parts, with plastic flow starting once a yield criterion is reached.
tags:
- elastoplasticity
- yield criterion
- flow rule
- plastic multiplier
- constitutive model
- strain split
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elastoplasticity is a constitutive behaviour in which the response is elastic until a yield criterion is reached, after which plastic flow occurs. The total strain (rate) is split into a recoverable elastic part and a permanent plastic part. Plastic flow is governed by a yield function and an associated flow rule that requires a plastic multiplier to be determined.

# Key facts

### Onset of plasticity
- Plastic deformation begins only when the stress reaches the yield criterion f(sigma)=0; below it only elastic deformation occurs [^R0581]
- Once the yield criterion is reached, purely elastic deformation turns into elastoplastic deformation and the yield criterion must not be violated [^R0552]

### Strain decomposition
- Total strain rate is the sum of elastic and plastic parts, the plastic part being permanent and the elastic part recoverable [^R0555]

### Flow rule
- The plastic strain rate is a nonnegative multiplier times the gradient of a convex potential [^R0581]
- The flow rule is termed associated when the yield function itself is used as the potential [^R0581]

### Numerical treatment
- When the yield criterion is quadratic, the two generic integration forms give identical results [^R0552]
- Elastoplastic formulations have no convenient functional, so the virtual work principle is discretized directly for finite element use [^R0555]

# Equations
- Yield criterion enforced at the end of the increment, with $f$ the yield function and $\bar{\varepsilon}$ the equivalent strain: $f[\sigma(t+\Delta t),\bar{\varepsilon}(t+\Delta t)]=0$ [^R0552]
- Elastic plus plastic strain rate, with $\dot\varepsilon$ the total strain rate, $\dot\varepsilon^e$ the elastic part and $\dot\varepsilon^p$ the plastic part: $\dot\varepsilon=\dot\varepsilon^e+\dot\varepsilon^p$ [^R0555]
- Associated plastic flow rule, with $\dot{\varepsilon}^p$ the plastic strain rate, $\dot{\lambda}^p \ge 0$ the plastic multiplier, $\varphi$ the potential and $\sigma$ the stress: $\dot{\varepsilon}^p = \dot{\lambda}^p \frac{\partial\varphi}{\partial\sigma}, \quad \dot{\lambda}^p \ge 0$ [^R0581]

# Practical guidance
- The yield criterion must be checked and not violated at the end of each increment [^R0552]
- Because no convenient functional exists, the virtual work principle should be discretized directly for finite element implementation [^R0555]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [material integration scheme](/process_design_simulation/material-integration-scheme.md)
- [plastic multiplier](/plasticity/plastic-multiplier.md)
- [hookes law](/plasticity/hookes-law.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 25, 26
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 14, 15
[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 17
