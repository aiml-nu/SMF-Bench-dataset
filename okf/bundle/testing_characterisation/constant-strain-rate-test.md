---
type: Test Method
title: constant strain-rate test
description: A tensile test that holds the true strain rate in the gage length constant by programming crosshead speed, often used to observe serrated flow.
tags:
- tensile test
- strain rate
- crosshead speed
- serrated flow
- PLC effect
- high temperature
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A constant strain rate test is a tensile test in which the crosshead velocity is controlled so that the strain rate in the specimen stays constant. A constant crosshead velocity instead gives a constant engineering strain rate and is used to observe serrated flow. Programmed-speed tests allow flow properties to be measured to large strain.

# Key facts

### Test control
- Crosshead speed is programmed with elongation so that the true strain rate in the gage length is held constant [^R0419]
- In a constant strain-rate test the specimen end moves at constant velocity [^R0407]
- Under constant velocity loading, the PLC effect appears as serrated stress-strain curves with visible strain bands on the gauge surface [^R0407]

### Specimen and furnace setup
- A reduced fillet region in the specimen minimises its contribution to overall extension [^R0419]
- A five zone furnace held 927 +/- 2 C with argon shielding to prevent oxidation [^R0419]

### Measurement and quenching
- Strain distribution in the gage length was measured with an etched grid pattern, and the specimen centre followed the desired strain rate well [^R0419]
- Specimens were quenched with high-velocity argon gas, giving a temperature drop of 600 C within 2 minutes to freeze the high-temperature microstructure [^R0419]

# Equations
- Programmed crosshead speed: $v = L_0\,\dot{\varepsilon}\,\exp(\dot{\varepsilon}\,t)$, where $v$ is crosshead speed, $L_0$ is initial gage length, $\dot{\varepsilon}$ is applied strain rate and $t$ is time from test start [^R0419]
- Engineering strain rate under constant end velocity: $\dot{e}_e = \frac{|V|}{L}$, where $\dot{e}_e$ is engineering strain rate, $V$ is imposed end velocity and $L$ is specimen length [^R0407]

# Practical guidance
- Use a reduced fillet region so that the gage length dominates the measured extension [^R0419]
- Shield the specimen with argon to prevent oxidation at high temperature [^R0419]
- Quench with high-velocity argon to freeze the high-temperature microstructure for later examination [^R0419]

# Related concepts

- [serrated flow](/formability_failure/serrated-flow.md)
- [machine effect](/testing_characterisation/machine-effect.md)
- [step strain-rate test](/testing_characterisation/step-strain-rate-test.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [grain growth](/hardening_microstructure/grain-growth.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 364, 368
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 3
