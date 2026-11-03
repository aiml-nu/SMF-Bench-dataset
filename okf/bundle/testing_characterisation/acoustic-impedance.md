---
type: Property
title: acoustic impedance
description: Acoustic impedance is the product of a material's density and the speed of sound in it, governing how much ultrasound is reflected or transmitted at a boundary.
tags:
- acoustic impedance
- ultrasound
- reflection coefficient
- density
- wave speed
- nondestructive testing
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Acoustic impedance is the product of material density and wave speed. It controls how much ultrasound is reflected and how much transmits across an interface between materials. The pressure reflection coefficient at a normal boundary depends on the impedances of the two materials [^R0025].

# Key facts
- Steel has acoustic impedance of about 47 MPa·s/m and aluminium about 17 MPa·s/m [^R0025].
- Steel-to-water pairs give a pressure reflection coefficient near -0.939 [^R0025].
- A positive pressure reflection coefficient indicates travel from an acoustically harder to a softer material [^R0025].
- Steel impedances were calculated from typical sound speeds of 5900 m/s for longitudinal waves and 3100 m/s for shear waves [^R0074].

# Equations
- $Z = \rho c$, where $Z$ is acoustic impedance, $\rho$ is density, and $c$ is speed of sound [^R0025].
- $R = \frac{Z_{II}-Z_I}{Z_{II}+Z_I}$, where $R$ is the pressure reflection coefficient at a normal boundary between materials I and II [^R0025].

# Related concepts

- [ultrasonic reflection coefficient](/testing_characterisation/ultrasonic-reflection-coefficient.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 41, 42, 43
[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 6
