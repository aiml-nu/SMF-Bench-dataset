---
type: Model
title: johnson-cook model
description: The Johnson-Cook model is an empirical, von Mises based flow stress law giving stress as a product of strain hardening, logarithmic strain-rate and thermal softening terms, widely used in high-rate forming simulations.
tags:
- constitutive model
- flow stress
- strain rate
- temperature
- hydrocode
- plasticity
aliases:
- johnson cook model
- johnson-cook constitutive model
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0362
  resource: /references/R0362.md
  title: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Johnson-Cook model is an empirical, phenomenological flow stress model giving flow stress as a function of effective plastic strain, strain rate and temperature. It is used in high-rate forming and hydrocode simulations of metals at large strains, high strain rates and high temperatures. It is von Mises (J2) based and cannot represent tension-compression asymmetry.[^R0374][^R0362][^R0043][^R0438]

# Key facts

### Structure and form
- Flow stress is a product of strain hardening, logarithmic strain-rate and thermal softening terms.[^R0374][^R0438][^R0432]
- The yield term is the yield stress at reference temperature; the hardening terms are B and n; the rate term is C; the thermal softening exponent is m.[^R0438][^R0374]
- Reference shear stress depends on effective plastic strain as a power law and on temperature through a term that decreases stress as temperature approaches melting temperature.[^R0104]

### Limitations
- The model has no difference between uniaxial tension and compression yield and fixes the pure-shear to tension yield ratio at 1/sqrt(3) (0.577).[^R0043]
- Johnson-Cook and piecewise linear plasticity models in LS-DYNA use classical J2 plasticity and cannot capture deviations from J2 flow.[^R0043]
- The model cannot represent variations of flow stress with strain rate, and its constants are valid only over a relatively small range of strain, strain rate and temperature.[^R0432]
- The Johnson-Cook equation gives no effect of strain rate on the maximum load point.[^R0374]

### Applications and calibration
- Used in Autodyn to model spallation in OFHC copper and to estimate temperature rises in crystals.[^R0374]
- Iron constants from Johnson and Cook were used as the basis for the Taylor impact comparison with Zerilli-Armstrong calculations.[^R0374]
- In a strain-localisation study, the strain-rate multiplier was used with C = 0.02, calibrated by logarithmic regression at plastic strain 0.1 with reference strain rate 0.01 1/s.[^R0055]
- For 20CrMo5, the temperature multiplier falls from 1.0 at 20 °C to 0.83 at 180 °C, 0.71 at 360 °C, 0.50 at 550 °C and 0.23 at 720 °C.[^R0055]
- The model is one of several phenomenological models reviewed for elevated temperature forming.[^R0438]

# Equations

General form (effective von Mises stress, with $A$ yield stress at reference temperature, $B$ and $n$ strain hardening constants, $C$ strain-rate constant, $m$ thermal softening exponent):

$\sigma = [A + B\bar{\varepsilon}_{pl}^{\,n}] \left[1 + C \ln\left(\frac{\dot{\bar{\varepsilon}}}{\dot{\bar{\varepsilon}}_0}\right)\right] \left[1 - \left(\frac{T - T_0}{T_m - T_0}\right)^{m}\right]$[^R0362][^R0432]

Where $\sigma$ is flow stress, $\bar{\varepsilon}_{pl}$ is effective plastic strain, $\dot{\bar{\varepsilon}}$ is strain rate, $\dot{\bar{\varepsilon}}_0$ is reference strain rate, $T$ is material temperature, $T_0$ is room temperature and $T_m$ is melting temperature.

Alternative form using homologous temperature $T^*$: $\sigma=(A+B\varepsilon^n)(1+C\ln\dot\varepsilon^*)(1-T^{*m})$[^R0438][^R0374]

Reference shear stress form: $\tau_k=\tau_0\left(1+b\frac{\bar{\gamma}}{\gamma_0}\right)^c\left(1-\left(\frac{\theta-\theta_0}{\theta_m-\theta_0}\right)^d\right)$, where $\bar{\gamma}$ is effective plastic strain, $\theta$ is temperature, $\theta_0$ room temperature, $\theta_m$ melting temperature, and $b$, $c$, $d$ are material constants.[^R0104]

# Practical guidance
- Calibrate the strain-rate term at a reference strain and reference strain rate, as in the strain-localisation study (C = 0.02 at plastic strain 0.1 and 0.01 1/s).[^R0055]
- Restrict use to the range of strain, strain rate and temperature over which the constants were determined, since the constants are valid only over a relatively small range.[^R0432]
- Where tension-compression asymmetry or strain-rate effects on the maximum load point matter, the model is not suitable without modification.[^R0043][^R0374]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [generalized yield surface](/plasticity/generalized-yield-surface.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [shear localization](/formability_failure/shear-localization.md)
- [thermal softening](/rate_temperature/thermal-softening.md)
- [rate-dependent plasticity](/rate_temperature/rate-dependent-plasticity.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [high strain rate forming](/rate_temperature/high-strain-rate-forming.md)
- [electrohydraulic forming](/tooling_equipment/electrohydraulic-forming.md)
- [zerilli-armstrong constitutive model](/process_design_simulation/zerilli-armstrong-constitutive-model.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 17, 18
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 138
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 14, 15
[^R0362]: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN (2015), p. 4
[^R0374]: High strain rate properties of metals and alloys (2008), p. 7, 12, 18, 19
[^R0432]: Electromagnetic forming: A review (2011), p. 18
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 20
