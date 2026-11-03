---
type: Phenomenon
title: adiabatic shear
description: Adiabatic shear is catastrophic localized slip driven by intense local heating that softens the material faster than work hardening can restore strength, typically at very high strain rates.
tags:
- adiabatic shear
- flow localization
- shear heating
- strain rate
- work hardening
- thermal softening
sources:
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0420
  resource: /references/R0420.md
  title: 'Hyperplasticity: Increased forming limits at high workpiece velocity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Adiabatic shear is a catastrophic form of localized slip in which intense local heating lowers the flow stress faster than work hardening can restore it. It is predicted to occur when the strain rate exceeds a critical value, and it promotes flow localisation at very high strain rates.[^R0339][^R0420]

# Key facts

### Mechanism
- In adiabatic slip, flow stress decreases due to intense localized heating at a rate exceeding the rate of work hardening, leading to catastrophic shear.[^R0339]
- Localised shear heating can promote flow localisation at very high strain rates.[^R0339][^R0420]

### Criterion and prediction
- Recht postulated that all materials should show unstable deformation above a critical strain rate, with catastrophic slip imminent when the ratio of stress changes due to strain and temperature reaches unity.[^R0339]

### Observations
- Basinski observed serrated stress-strain curves in aluminum at 4.2 K, attributed to adiabatic local heating causing load drops.[^R0339]

### Strain rate ranges
- Adiabatic shear is not usually an issue until strain rates exceed about 10^3 1/s.[^R0420]
- For plastic strain rates above 10^-2 1/s the temperature distribution is well approximated as adiabatic.[^R0420]

# Equations
- Instability criterion (as postulated by Recht): the ratio of the stress change due to strain to the stress change due to temperature reaches unity, i.e. $\left|\dfrac{\partial \sigma/\partial \varepsilon}{\partial \sigma/\partial T}\right| = 1$, where $\sigma$ is flow stress, $\varepsilon$ is strain and $T$ is temperature. The notes state this condition in words only; the symbolic form is a restatement.[^R0339]

# Practical guidance
- Adiabatic shear is generally not a concern below strain rates of about 10^3 1/s, while temperature fields can be treated as adiabatic for plastic strain rates above 10^-2 1/s.[^R0420]

# Related concepts

- [plastic instability](/formability_failure/plastic-instability.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)
- [hyperplasticity](/formability_failure/hyperplasticity.md)
- [strain rate](/rate_temperature/strain-rate.md)

[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 4, 8, 10
[^R0420]: Hyperplasticity: Increased forming limits at high workpiece velocity (1994), p. 5
