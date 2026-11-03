---
type: Phenomenon
title: stick-slip
description: Stick-slip is alternating sticking and sliding at a frictional interface, producing vibration, noise and erratic force or torque, and it also acts as a nonlinear source in ultrasonic testing.
tags:
- friction
- stick-slip
- vibration
- noise
- tribology
- ultrasonics
aliases:
- stick slip
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0460
  resource: /references/R0460.md
  title: Bending Under Tension Test with Direct Friction Measurement
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stick-slip is alternating sticking and sliding motion at a frictional interface. The periodic sticking and slipping releases vibrational energy and radiates audible noise. Under oscillating shear, the same mechanism acts as a nonlinear source of ultrasonic harmonics. In sheet metal drawing it appears as erratic punch force or torque fluctuation.

# Key facts

### Onset conditions
- Stick-slip at the interface is activated when the incident or ultrasonic shear stress reaches the frictional limit, tau greater than mu sigma [^R0025][^R0025]
- Stick-slip is more readily activated at large incident amplitude, low contact stress and low friction coefficient [^R0025]
- A narrowing gap between static and kinetic friction coefficients drives the transition from stick-slip to continuous sliding [^R0023]

### Vibration, noise and wear
- Stick-slip involves alternating static and kinetic friction phases; the periodic sticking and slipping produces vibrations that radiate as noise [^R0023]
- Stick-slip motion can generate noise, so friction dynamics must be controlled to prevent it [^R0023]
- Wear that changes the contact interface can cause stick-slip vibrations and an increased friction coefficient that amplify noise [^R0023]
- Slip amplitudes are only in the order of nanometres, yet they occur repeatedly and may cause fretting on the contacting surface [^R0025]

### Ultrasonic nonlinearity
- The nonlinear nature of stick-slip in friction may be the source of ultrasonic nonlinearity at a contact [^R0025]
- Stick-slip motion generates contact nonlinearity, producing odd harmonics; the third harmonic shows a rise-then-drop trend with increasing normal stress [^R0025]
- In a one-dimensional numerical model, slip-induced nonlinearity is strongest at low contact stress and is suppressed at high contact pressure [^R0025]

### Sheet metal forming observations
- Severe stick-slip occurred in poorly lubricated aluminium drawing at high speed and may have caused errors in measured punch force [^R0459]
- At 45 C tool temperature, severe stick-slip with high-frequency noise appeared near 170 mm drawing length after an initial steady torque increase [^R0460]

# Equations
- Slip condition used in the appendix model: $|\tau| \geq \mu \sigma$, where $\tau$ is the shear stress at the contact, $\mu$ is the friction coefficient and $\sigma$ is the normal contact stress; the interface slips when this is reached [^R0025]

# Practical guidance
- Friction dynamics should be controlled to prevent stick-slip noise [^R0023]
- Stick-slip risk rises with poor lubrication and high drawing speed in aluminium drawing, and its effect on measured punch force should be considered [^R0459]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [friction-induced noise](/tribology/friction-induced-noise.md)
- [mode-coupling](/springback_residual/mode-coupling.md)
- [static friction coefficient](/tribology/static-friction-coefficient.md)
- [coulomb friction law](/tribology/coulomb-friction-law.md)
- [contact acoustic nonlinearity](/rate_temperature/contact-acoustic-nonlinearity.md)
- [contact pressure](/tribology/contact-pressure.md)
- [contact harmonic generation](/testing_characterisation/contact-harmonic-generation.md)
- [dimensionless stress](/tribology/dimensionless-stress.md)
- [contact nonlinearity](/tribology/contact-nonlinearity.md)
- [fretting](/tribology/fretting.md)
- [lubrication](/tribology/lubrication.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 3, 10, 26, 27
[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 3, 195, 197, 200, 203, 206, 236, 237, 249, 250
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 46
[^R0460]: Bending Under Tension Test with Direct Friction Measurement (2006), p. 7
