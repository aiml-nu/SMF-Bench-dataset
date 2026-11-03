---
type: Equipment
title: ultrasonic transducer
description: A packaged piezoelectric probe, available as normal incidence shear wave or angle beam types, used to launch and receive ultrasonic waves in a test setup.
tags:
- ultrasonics
- transducer
- probe
- shear wave
- angle beam
- couplant
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
An ultrasonic transducer is a commercial, packaged piezoelectric assembly used to launch and receive ultrasonic waves in a test setup. It typically includes damping material, a protective layer and a housing. Shear wave probes, including normal incidence and angle beam types, are among the commercial probe types described for ultrasonic measurement [^R0025].

# Key facts

### Probe types
- Normal incidence shear wave transducers and angle beam transducers are the commercial probe types described for ultrasonic measurement [^R0025].
- Angle beam transducers use a longitudinal probe on a fixed-angle wedge and Snell's law with mode conversion to produce a shear wave at a specific angle [^R0025].

### Construction
- Damping material is attenuative and dense, dissipating back-face ultrasound, suppressing reverberation and protecting the element from shocks [^R0025].
- A quarter-wavelength protective layer is normally used to bridge the acoustic impedance difference between the piezoelectric element and the test specimen [^R0025].

### Coupling and polarisation
- Shear wave transducers need a high-viscosity couplant because shear waves do not propagate in liquid [^R0025].
- In pitch-catch or through-transmission setups the polarisation directions of both probes must be aligned for shear signals to be captured [^R0025].

# Equations
- Snell's law (angle beam refraction): $\frac{\sin\theta_1}{v_1}=\frac{\sin\theta_2}{v_2}$, where $\theta_1$ and $\theta_2$ are the incident and refracted angles and $v_1$ and $v_2$ are the wave speeds in the two media [^R0025].

# Practical guidance
- Use a high-viscosity couplant for shear wave transducers, since shear waves do not propagate in liquid [^R0025].
- Align the polarisation directions of both probes in pitch-catch or through-transmission setups so shear signals are captured [^R0025].
- Use a quarter-wavelength protective layer to bridge the acoustic impedance difference between the piezoelectric element and the specimen [^R0025].

# Related concepts

- [piezoelectric element](/tooling_equipment/piezoelectric-element.md)
- [shear wave](/rate_temperature/shear-wave.md)
- [near field effect](/testing_characterisation/near-field-effect.md)
- [ultrasonic signal characteristics](/testing_characterisation/ultrasonic-signal-characteristics.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 14, 53, 54
