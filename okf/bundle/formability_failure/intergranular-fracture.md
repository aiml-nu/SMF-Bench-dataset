---
type: Defect
title: intergranular fracture
description: Intergranular fracture is brittle failure along grain boundaries, promoted by impurity segregation such as phosphorus, arsenic or sulfur.
tags:
- fracture
- grain boundary
- segregation
- brittle fracture
- cleavage
- phosphorus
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
Intergranular fracture is brittle failure that proceeds along grain boundaries rather than through grains. It is often promoted by segregation of impurities such as P, As or S to the boundaries. In ferritic steels, carbon segregation suppresses it while phosphorus segregation promotes it [^R0050].

# Key facts

### Occurrence and segregation
- Intergranular fracture is often observed when impurities such as P, As or S segregate at grain boundaries [^R0050].
- Carbon segregation along grain boundaries in iron tends to suppress intergranular brittleness [^R0050].
- Theoretical calculations indicate intergranular fracture would be expected in many polycrystalline metals, but in ferritic steels it is usually not observed because carbon segregation reinforces grain boundaries [^R0050].

### Phosphorus effects
- The critical intergranular fracture stress decreases linearly with the amount of phosphorus segregated on grain boundaries [^R0050].
- Intergranular fracture only occurs once a minimum of about 5-10% phosphorus coverage is reached [^R0050].
- Critical fracture stress in a low alloy steel has been studied as a function of phosphorus monolayer coverage at grain boundaries [^R0050].

### Temperature and statistics
- The critical intergranular fracture stress increases with test temperature, so the Beremin model needs a temperature-dependent Weibull stress [^R0050].
- The Weibull shape factor for intergranular fracture (about 10) is lower than for cleavage (about 20), giving larger scatter [^R0050].

### Data availability
- Very few quantitative studies relate intergranular fracture toughness to the amount of impurities segregated at grain boundaries [^R0050].

### Cleavage versus intergranular competition
- The transition from cleavage to intergranular fracture occurs when RCI is below one, where RCI depends on the boundary free energy and the cleavage surface free energy [^R0050].
- Cottrell showed that in pure metals the boundary free energy scales with the shear modulus and the cleavage surface free energy with the bulk modulus, so RCI approximately equals 1.20 minus a constant times the ratio of shear to bulk modulus, with the constant close to one [^R0050].

# Equations
- Cleavage versus intergranular ratio: $R_{CI} = 1.20 - \frac{\gamma_b}{2\gamma_S}$, where $\gamma_b$ is the boundary free energy per unit area, $\gamma_S$ is the free energy of a cleavage surface; intergranular fracture occurs when $R_{CI}<1$ [^R0050].
- Modified Weibull stress with temperature dependence: $\sigma^m_{WW}=\int_{V}\sigma_I^m[1+\lambda(T-T'_o)]^m\,dV/V_o$, where $\lambda>0$ is a material parameter, $T'_o$ is a reference temperature, $m$ is the Weibull shape factor, $\sigma_I$ is the principal stress and $V_o$ is the reference volume [^R0050].

# Related concepts

- [cleavage fracture](/formability_failure/cleavage-fracture.md)
- [grain boundary crossing](/formability_failure/grain-boundary-crossing.md)
- [temper embrittlement](/hardening_microstructure/temper-embrittlement.md)
- [beremin model](/formability_failure/beremin-model.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 7, 19, 20, 74, 98
