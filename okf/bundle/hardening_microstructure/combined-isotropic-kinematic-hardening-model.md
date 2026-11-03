---
type: Model
title: combined isotropic-kinematic hardening model
description: A crystal plasticity hardening model that combines forest (isotropic) hardening with back-stress (kinematic) hardening, including strain and stress memory terms, to reproduce uniaxial ratcheting better than classical combined hardening.
tags:
- crystal plasticity
- kinematic hardening
- isotropic hardening
- ratcheting
- back-stress
- hardening model
aliases:
- combined isotropic kinematic hardening model
sources:
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The combined isotropic kinematic (IK) model is a crystal plasticity hardening formulation that couples forest (isotropic) hardening with back-stress (kinematic) hardening. The kinematic term carries strain and stress memory parameters, which allows it to reproduce uniaxial ratcheting more closely than the classical combined model. The classical form of combined isotropic and kinematic hardening cannot capture strain path effects.[^R0301][^R0302]

# Key facts
### Ratcheting and cyclic behaviour
- Under uniaxial stress-controlled loading (100 MPa mean stress, 150 MPa amplitude) the IK model predicts axial ratcheting close to experiment, capturing the rapid initial rise and steady later growth.[^R0301]
- Under axial cycling the back-stress build-up suppresses peak torsional strain in later cycles for the Square, Cross and Circle paths; the PP model shows no such suppression.[^R0301]

### Hardening structure
- Kinematic hardening depends only on slip on each system, while isotropic (forest) hardening depends on total slip on all systems.[^R0301]
- The kinematic term includes strain and stress memory parameters that are reset on glide reversal.[^R0301]

### Parameter identification
- Parameters were identified from strain-controlled cyclic hysteresis loops at 0.6% and 0.8% strain amplitude, because monotonic data alone are insufficient.[^R0301]

### Forming performance
- In the cross die the combined isotropic/kinematic model under-predicts the required punch force and gives a more localised equivalent plastic strain distribution than the strain path dependent models.[^R0302]
- Its CPU time and robustness are similar to isotropic hardening, with 600 steps and 1.4 h run time.[^R0302]

# Equations
- Slip rate with resolved shear stress reduced by back-stress and divided by forest stress: $\dot{\gamma}^\alpha=\dot{\gamma}_0\left(\frac{\tau^\alpha-\tau^\alpha_{bs}}{\tau^\alpha_{for}}\right)^n$, where $\dot{\gamma}_0$ is the reference slip rate, $\tau^\alpha$ the resolved shear stress, $\tau^\alpha_{bs}$ the back-stress, $\tau^\alpha_{for}$ the forest stress and $n$ the rate sensitivity.[^R0301]
- Forest self-hardening modulus as a function of total accumulated slip $\Gamma$: $h^{\alpha\alpha}_{for}=h_{s,for}+\left(h_{0,for}-h_{s,for}+\Gamma\frac{h_{0,for}h_{s,for}}{\tau_{s,for}}\right)e^{-\Gamma\frac{h_{0,for}}{\tau_{s,for}}}$, where $h_{0,for}$ and $h_{s,for}$ are the initial and saturation moduli and $\tau_{s,for}$ the saturation forest resistance.[^R0301]
- Back-stress self-hardening modulus: $h^{\alpha\alpha}_{bs}=h_{s,bs}+\left(h_{0,bs}-h_{s,bs}+(\gamma^\alpha-\gamma^\alpha_0)\left(\frac{h_{0,bs}h_{s,bs}}{\tau_{s,bs}+\chi^\alpha_0}\right)\right)e^{-(\gamma^\alpha-\gamma^\alpha_0)\frac{h_{0,bs}}{\tau_{s,bs}+\chi^\alpha_0}}$, where $\gamma^\alpha_0$ is the strain memory, $\chi^\alpha_0$ the stress memory, $\gamma^\alpha$ the slip on that system, and $h_{0,bs}$, $h_{s,bs}$, $\tau_{s,bs}$ the back-stress initial, saturation and saturation parameters.[^R0301]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [strain ratcheting](/hardening_microstructure/strain-ratcheting.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [stress path](/hardening_microstructure/stress-path.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)

[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 4, 5, 6, 8, 12, 13
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 135, 136, 137
