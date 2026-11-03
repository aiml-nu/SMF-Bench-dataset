---
type: Phenomenon
title: shock induced plasticity
description: Plastic flow under shock loading is governed by generation of dislocations or twins at the shock front rather than by the mobility of resident dislocations.
tags:
- shock loading
- plasticity
- dislocation generation
- twinning
- shock front
- high strain rate
sources:
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Under shock loading, plastic flow of metals is controlled by dislocation or twin generation at the shock front rather than by the mobility of resident dislocations. This applies at pressures above the SHPB range and at the highest strain rates. Shock waves are idealised as pressure, temperature and density discontinuities across a front of negligible thickness.

# Key facts

### Control mechanism
- Under shock loading, plasticity shifts from being controlled by mobility of resident dislocations to being controlled by dislocation or twin generation at the shock front [^R0374]
- At the highest strain rates of shock loading, plastic flow stress is controlled by dislocation or twinning defect generation rather than by defect mobility [^R0374]
- Shockless isentropic compression over nanoseconds gives higher compressive strength because dislocation drag acts on the resident mobile dislocations [^R0374]

### Shock modelling
- Shock wave loading is modelled as a discontinuity in pressure, temperature and density across an idealised shock front of negligible thickness, with a one-dimensional state of strain in the propagation direction [^R0374]
- Shock-induced dislocation generation for copper is modelled as a nanoscale sequence of residual dislocation dipoles formed along the propagating shock direction [^R0374]

### Twinning
- Shock-induced plasticity in Armco iron was attributed by Arnold to deformation twinning onset, and a lower limiting twin nucleus volume was estimated for iron and tantalum [^R0374]

# Equations
- Strain rate from dislocation generation: $\dot{\varepsilon} = \frac{1}{m}\frac{d\rho}{dt}\,b\,\Delta x_d$ [^R0374], where $m$ is the orientation factor, $\rho$ the dislocation density, $b$ the Burgers vector, $\frac{d\rho}{dt}$ the generation rate and $\Delta x_d$ the mean distance moved by dislocations.
- Flow stress for dislocation generation at limiting small activation volume: $\sigma \approx \frac{2\Delta G_0^{*}}{V_0^{*}} - \frac{2k_BT}{V_0^{*}}\ln\left(\frac{\dot\varepsilon_0}{\dot\varepsilon}\right)$ [^R0374], where $\Delta G_0^{*}$ is the reference Gibbs free energy for dislocation creation without stress, $V_0^{*}$ the limiting small activation volume, $k_B$ the Boltzmann constant, $T$ the temperature, $\dot\varepsilon$ the strain rate and $\dot\varepsilon_0$ the reference upper limiting strain rate.

# Related concepts

- [deformation twinning](/hardening_microstructure/deformation-twinning.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [dislocation generation](/hardening_microstructure/dislocation-generation.md)
- [split hopkinson pressure bar testing](/testing_characterisation/split-hopkinson-pressure-bar-testing.md)
- [thermal activation strain rate analysis](/rate_temperature/thermal-activation-strain-rate-analysis.md)

[^R0374]: High strain rate properties of metals and alloys (2008), p. 1, 2, 3, 15, 16, 20
