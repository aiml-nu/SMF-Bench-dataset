---
type: Phenomenon
title: contact acoustic nonlinearity
description: Nonlinear ultrasonic effect in which a compressed rough (imperfect) contact interface generates higher-order harmonics through opening, closing or slip at high acoustic power.
tags:
- ultrasound
- contact nonlinearity
- harmonics
- rough interface
- stick-slip
- shear waves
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
Contact acoustic nonlinearity is the generation of higher-order harmonics when high-amplitude ultrasound passes through or reflects from an imperfect, rough, compressed contact interface. Low-power ultrasound leaves the contact state unchanged and stays linear, whereas high-power ultrasound can open, close or slip the interface. The resulting repeated opening, closing or slip produces the nonlinear response.

# Key facts

### Onset and mechanism
- Low-power ultrasound passing a contact interface is linear and elastic and does not change the contact state; high-power ultrasound can open, close or slip an interface, producing nonlinearity [^R0025]
- Ultrasound propagates across a contact interface only when the imperfect contact is closed under compression; under tension the interface is open and blocks waves, giving the clapping mechanism that produces harmonics [^R0025]
- Stick-slip motion in friction is proposed as a source of the contact nonlinearity [^R0025]

### Harmonic content
- When high-power bulk shear ultrasound propagates through a compressed rough contact interface, odd-order harmonics (3f, 5f, etc.) are generated in both transmitted and reflected waves [^R0025]
- For a shear wave interacting with a frictional contact, only odd higher-order harmonics are generated numerically, and the odd harmonic amplitudes are much smaller than the second harmonic of longitudinal waves [^R0025]

### Dependence on contact stress and angle
- The third harmonic first increases and then decreases as contact stress rises, so stick-slip nonlinearity occurs at low contact stress and is restricted at high contact pressure [^R0025]
- Harmonic generation at a contact depends strongly on incidence angle; at oblique incidence, clapping and slipping effects occur even with shear-polarised waves [^R0025]

# Practical guidance
- Use high-power excitation, since low-power ultrasound does not change the contact state and produces no contact nonlinearity [^R0025]
- Expect stick-slip-driven nonlinearity mainly at low contact stress, as it is restricted at high contact pressure [^R0025]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [stick-slip](/tribology/stick-slip.md)
- [third harmonic](/testing_characterisation/third-harmonic.md)
- [contact pressure](/tribology/contact-pressure.md)
- [shear wave](/rate_temperature/shear-wave.md)
- [stick-slip phenomenon](/tribology/stick-slip-phenomenon.md)
- [interfacial stiffness](/testing_characterisation/interfacial-stiffness.md)
- [harmonic generation](/testing_characterisation/harmonic-generation.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 3, 26, 47, 48, 49
