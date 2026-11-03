---
type: Property
title: plastic multiplier
description: The plastic multiplier is a scalar that sets the magnitude of the plastic strain increment and is fixed so the stress returns to the yield surface.
tags:
- plasticity
- plastic multiplier
- yield surface
- consistency condition
- GYS model
- return mapping
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plastic multiplier is a scalar factor, usually denoted lambda, that controls the magnitude of the plastic strain increment. It is chosen so that the stress lies on the yield surface at the end of an increment. Under the GYS model its rate equals the effective plastic strain rate.[^R0043][^R0552]

# Key facts

### Relation to effective plastic strain
- In the GYS model the increment of the effective plastic strain equals the increment of the plastic multiplier, so the yield stress versus effective plastic strain input curve can be interpolated directly.[^R0043]

### Loading-unloading and consistency
- Kuhn-Tucker loading-unloading conditions require lambda-dot >= 0, f <= 0 and lambda-dot f = 0.[^R0043]
- The consistency condition f-dot = 0 determines the plastic multiplier during plastic flow.[^R0043]

### Role in time integration
- The plastic multiplier increment is determined so that the yield function is zero at the end of the time increment, which prevents violation of the yield criterion.[^R0552]

# Equations
- $\dot{\bar\varepsilon}^p=\dot\lambda$, where $\dot{\bar\varepsilon}^p$ is the effective plastic strain rate and $\dot\lambda$ is the plastic multiplier rate, valid in the GYS model.[^R0043]
- Loading-unloading conditions: $\dot\lambda \ge 0$, $f \le 0$, $\dot\lambda f = 0$, where $f$ is the yield function.[^R0043]
- Consistency condition: $\dot f = 0$ during plastic flow.[^R0043]

# Practical guidance
- Determine the plastic multiplier increment so that the yield function is zero at the end of the time increment to avoid yield criterion violation.[^R0552]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [yield surface](/plasticity/yield-surface.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [elastoplasticity](/plasticity/elastoplasticity.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 40, 46, 47
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 26
