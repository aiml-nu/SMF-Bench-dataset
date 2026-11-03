---
type: Model
title: flow theory of plasticity
description: 'Incremental flow theory of plasticity: yield condition, normality flow rule, hardening and loading-unloading conditions, used for path-dependent sheet forming and bifurcation analysis.'
tags:
- plasticity
- flow theory
- yield surface
- normality rule
- bifurcation
- sheet metal forming
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0316
  resource: /references/R0316.md
  title: Wrinkling of Curved Thin Sheet Metal
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0381
  resource: /references/R0381.md
  title: An Analysis of Wrinkling in the Swift Cup Test
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0574
  resource: /references/R0574.md
  title: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flow theory of plasticity is an incremental plasticity framework comprising a yield condition, a flow rule, a hardening rule and loading-unloading conditions, and it is valid for path-dependent loading [^R0043]. The yield criterion determines whether the material is elastic or plastic [^R0043]. Plastic strain increments follow the normality rule to a smooth yield surface [^R0330][^R0381]. The book introduces this theory as the foundation for analysing sheet metal forming processes [^R0574].

# Key facts

### Constitutive structure
- Constitutive equations consist of a yield condition, a flow rule, a strain-hardening rule and loading-unloading conditions [^R0043].
- Metals are strain-hardening materials, regarded as stable under Drucker's postulate [^R0043].
- In J2 flow theory the instantaneous moduli depend on the tangent modulus Et and the effective stress; Et is the slope of the true stress versus natural strain curve in simple tension [^R0456][^R0455].
- The incremental modulus is the Young's modulus E before the tangent modulus is applied [^R0316].

### Stability and yield surface
- With a smooth Mises yield surface, plastic strain-rate is always parallel to the yield normal, which stabilizes flow because sudden stress-rate changes do not change the flow pattern instantly [^R0330].
- The flow theory permits development of yield-surface corners in bifurcation analysis [^R0455].

### Bifurcation and buckling predictions
- Flow theory with a smooth yield surface gives critical wrinkling stresses and average hoop stresses at bifurcation much higher than the beam-model bounds, while deformation theory matches them more closely [^R0381].
- Flow theory predicts higher critical stresses than deformation theory for bifurcation and buckling [^R0316][^R0455].
- For wrinkling, flow theory predicts an increasing critical punch load at drawing ratios below about 1.6, whereas deformation theory predicts a decreasing one [^R0381].
- Flow theory is generally less accurate than deformation theory for predicting plastic buckling loads [^R0455].
- J2 flow theory imperfection-sensitivity analyses are strongly sensitive to initial imperfections, in contrast to J2 deformation theory bifurcation predictions [^R0456].
- Marciniak-Kuczynski analyses generally assume flow theory with a smooth yield surface, which need unrealistically large initial imperfections to fit observed necks [^R0330].
- Flow theory cannot give biaxial necking without imperfections [^R0330].
- Necking analysis uses flow theory alongside deformation theory [^R0381].

# Equations
- Normality flow rule: $\dot{\varepsilon}^p_{ij}=\frac{1}{h}\, m_{ij}\,(m_{kl}\dot{\sigma}_{kl})$ [^R0330], where $\dot{\varepsilon}^p_{ij}$ is the plastic strain-rate tensor, $m_{ij}$ the unit normal to the yield surface, $\dot{\sigma}_{kl}$ the stress-rate tensor and $h$ the hardening modulus.
- Plastic strain rate with effective stress: $\dot{\varepsilon}^p_{ij}=\frac{1}{h}\frac{\partial\sigma_e}{\partial\sigma_{ij}}\frac{\partial\sigma_e}{\partial\sigma_{kl}}\dot{\sigma}_{kl}$ [^R0381], where $\sigma_e$ is the effective stress.
- Inverted J2 flow theory for plastic loading: $\sigma_{ij}=\frac{2E}{3}[\dot\epsilon_{ij}-Q S_{ij}S_{kl}\dot\epsilon_{kl}]+\delta_{ij}p$ [^R0455], where $S_{ij}$ is the stress deviator, $E$ the Young's modulus, $p$ the hydrostatic pressure, and $Q=-\frac{3}{2}\left(1-\frac{E_t}{E}\right)/\sigma_e^2$ with $E_t$ the tangent modulus and $\sigma_e$ the effective stress.
- Simplified J2 flow theory rate law: $\dot{\varepsilon}_{ij}=\frac{3}{2E}\dot{s}_{ij}+\frac{3\alpha}{2E_t}\ldots$ [^R0456], where $\dot{s}_{ij}$ is the stress-rate deviator and $\alpha=1$ when yielding and $0$ otherwise (the source statement is truncated).

# Practical guidance
- For wrinkling and buckling predictions, the notes indicate that deformation theory is closer to the beam-model bounds than flow theory, so flow theory results should be interpreted with this in mind [^R0381][^R0455].

# Related concepts

- [deformation theory of plasticity](/plasticity/deformation-theory-of-plasticity.md)
- [yield surface](/plasticity/yield-surface.md)
- [sheet necking](/formability_failure/sheet-necking.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [plastic buckling](/plasticity/plastic-buckling.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [yield vertex](/plasticity/yield-vertex.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 35, 38
[^R0316]: Wrinkling of Curved Thin Sheet Metal (1985), p. 6
[^R0330]: Localized necking in thin sheets (1975), p. 2, 7
[^R0381]: An Analysis of Wrinkling in the Swift Cup Test (1980), p. 2, 5, 7
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 128, 129, 130
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 128, 129, 130
[^R0574]: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
