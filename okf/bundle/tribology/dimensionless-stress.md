---
type: Property
title: dimensionless stress
description: Dimensionless stress xi is a normalised ratio of friction stress to the oscillating ultrasonic shear stress at a contact interface, used to classify stick and slip states and compare nonlinear response.
tags:
- dimensionless stress
- friction
- ultrasonic contact
- stick-slip
- nonlinear acoustics
- contact mechanics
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
Dimensionless stress xi is the ratio of the frictional stress to the tangential oscillating stress produced by shear ultrasound at a contact interface. It indicates whether the interface sticks, slips, or is effectively frictionless. It is also used as a normalised contact stress to compare nonlinear response across different conditions.

# Key facts

### Definition and stick-slip classification
- Dimensionless stress xi is defined as the friction coefficient times normal stress, divided by shear modulus times wave number times contact displacement amplitude [^R0025]
- A dimensionless stress of 1 or more means the contact is bonded with no relative motion (stick) [^R0025]
- Values between 0 and 1 mean the interface alternates between stick and slip [^R0025]

### Experimental behaviour
- In experiments on the pair S1-S4, nonlinear stick-slip motion was activated at higher shear stress and lower normal stress, where dimensionless stress fell within 0 to 1 [^R0025]

### Collapse and harmonic behaviour
- Results for different amplitudes and friction coefficients collapse onto a common curve when plotted against dimensionless stress xi [^R0025]
- When plotted against dimensionless stress, the fundamental and third harmonic trends match the trends seen against absolute contact stress [^R0025]
- Harmonic generation peaks from xi = 0.5 [^R0025]

# Equations
- $\xi=\frac{\mu\sigma}{G k A_{contact}}$, where $\xi$ is the dimensionless stress, $\mu$ the friction coefficient, $\sigma$ the normal stress, $G$ the shear modulus, $k$ the wave number, and $A_{contact}$ the contact displacement amplitude of shear ultrasound [^R0025]
- $\xi=\frac{\mu\sigma}{G k A_0}$, the ratio of applied tangential friction stress to ultrasonic shear stress amplitude, where $A_0$ is the shear stress amplitude term in the source's notation [^R0025]

# Practical guidance
- Keep xi between 0 and 1 to obtain the alternating stick-slip regime in which nonlinear motion is activated, per the S1-S4 experiments [^R0025]

# Related concepts

- [stick-slip](/tribology/stick-slip.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [contact nonlinearity](/tribology/contact-nonlinearity.md)
- [frictional interface stick-slip nonlinearity](/hardening_microstructure/frictional-interface-stick-slip-nonlinearity.md)
- [third harmonic generation](/testing_characterisation/third-harmonic-generation.md)
- [harmonic generation](/testing_characterisation/harmonic-generation.md)
- [stick-slip motion at a frictional interface](/tribology/stick-slip-motion-at-a-frictional-interface.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 87, 96, 99, 101, 191, 193
