---
type: Model
title: beremin model
description: 'Beremin model: a Weibull weakest-link local approach for cleavage fracture that integrates the Weibull stress over the plastic zone or stressed volume.'
tags:
- cleavage fracture
- weibull stress
- local approach
- beremin model
- weibull modulus
- fracture toughness
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Beremin model is a Weibull-type weakest-link local approach for brittle cleavage fracture. It integrates a Weibull stress over the plastic zone (stressed volume) and uses a Weibull shape factor m together with a scale parameter. It is classed as an uncoupled local fracture model. [^R0050]

# Key facts

### Model basis and parameters
- The Beremin model is an uncoupled local approach used to produce fracture loci for brittle cleavage. [^R0050]
- The model uses only two independent parameters: the Weibull shape factor m and the product σu^m Vu; m is close to 20 for structural steels when no threshold is introduced. [^R0050]
- The Weibull shape factor m is theoretically temperature independent. [^R0050]
- Lower Weibull shape factor values are obtained when a threshold stress is introduced, and low m values are also seen for intergranular fracture. [^R0050]

### Damage integral formulation
- In the Beremin model the damage integral uses g(T,nu) = 0.846 sinh(3T/2) + 0.008 nu cosh(3T/2) and the critical value Dc equals ln((R/R0)c). [^R0050]
- The Beremin and Johnson-Cook models use the Rice-Tracey void growth equation in integrated form as their basis, which is strictly valid only under proportional loading. [^R0050]
- Uncoupled models with constant Dc show a decrease in strain to failure with increasing stress triaxiality; the original form is limited to moderate to high triaxiality. [^R0050]

### Size effect and temperature
- The size effect in Beremin-based fracture toughness scales with K^4 B, because the plastic zone volume scales as R^2 B with R proportional to K^2. [^R0050]
- Fracture toughness of A508 steel with intergranular fracture was represented by the Beremin model once the Weibull stress includes a temperature dependence. [^R0050]
- Below the reference temperature, intergranular fracture occurs at lower stresses than predicted by the original Weibull stress. [^R0050]

# Equations
- Cleavage failure probability of a volume V under uniform stress σ: $P_R = 1 - \exp\left[-\frac{V}{V_o}\left(\frac{\sigma}{\sigma_u}\right)^m\right]$, where $\sigma_u$ is the scale parameter, $V_o$ the reference volume and $m$ the Weibull modulus. [^R0050]
- Weibull stress over the plastic zone: $\sigma_W = \left(\frac{1}{V_u}\int_{PZ}\sigma_1^m dV\right)^{1/m}$, where $\sigma_1$ is the maximum principal stress, $V_u$ the reference volume and $m$ the Weibull modulus. [^R0050]
- Fracture toughness distribution under small scale yielding: $P_{R} = 1 - \exp\left[-\frac{K_{Ic}^4 B \sigma_y^{m-4}}{C_{mn}}\frac{V_u}{\sigma_u^m}\right]$, where $B$ is thickness, $\sigma_y$ yield strength, and $C_{mn}$ a factor depending on hardening exponent $n$ and $m$. [^R0050]
- Damage-based fracture initiation criterion: $\int_0^{\varepsilon_i} g(T,L)\, d\varepsilon_{eq} = D_c$, where $\varepsilon_i$ is the fracture strain, $g$ the memory function of triaxiality $T$ and Lode parameter $L$, and $D_c$ the critical damage constant. [^R0050]

# Related concepts

- [fracture locus](/formability_failure/fracture-locus.md)
- [cleavage fracture](/formability_failure/cleavage-fracture.md)
- [ductile fracture by void growth and coalescence](/formability_failure/ductile-fracture-by-void-growth-and-coalescence.md)
- [void growth rate](/formability_failure/void-growth-rate.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [weibull stress](/formability_failure/weibull-stress.md)
- [master curve](/formability_failure/master-curve.md)
- [size effect](/plasticity/size-effect.md)
- [intergranular fracture](/formability_failure/intergranular-fracture.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 13, 14, 15, 16, 20, 63, 64, 65, 133
