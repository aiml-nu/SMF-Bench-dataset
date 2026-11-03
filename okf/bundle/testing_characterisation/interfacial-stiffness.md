---
type: Property
title: interfacial stiffness
description: Stiffness of a contact interface defined as the rise in contact pressure per unit decrease in surface separation, nonlinear and measurable ultrasonically.
tags:
- contact mechanics
- interface stiffness
- rough surfaces
- ultrasonics
- joints
- nonlinearity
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
Interfacial stiffness describes how strongly a contact interface resists changes in separation between two adjacent surfaces. It is defined as the increase in contact pressure divided by the increase in separation (equivalently, the negative slope of nominal pressure against separation). It is nonlinear, ranging from zero for no contact to infinity for perfect or full contact. It can be linked to ultrasonic reflection or transmission coefficients.

# Key facts

### Definition and behaviour
- Interfacial stiffness is the increase in contact pressure on adjacent surfaces divided by the increase in separation between them [^R0025][^R0074]
- It is nonlinear, and infinite stiffness represents perfect contact [^R0025]
- It ranges from zero for no contact to infinity for full contact, and increases over the applied normal stress range [^R0025]
- Contact nonlinearity only peaks at relatively low interfacial stiffness, meaning nonlinear shear interaction occurs while contact is still less conformal [^R0025]

### Measurement
- Interfacial stiffness can be linked to the ultrasonic reflection or transmission coefficient, making it measurable by ultrasound [^R0025]
- The measurable limit of interfacial stiffness of a rough contact is about 1 GPa per micron according to the cited authors' knowledge [^R0074]
- Normal stiffness during first loading follows an approximately linear relationship with normal pressure, which allowed a calibration route for contact stiffness maps; predictions only hold for first loading [^R0074]

### Engineering significance
- Rough contact interfaces necessarily reduce the overall stiffness of a mechanical component and matter for static and dynamic analysis of joints and sliding elements [^R0074]

# Equations
- $K = -\frac{dP_{nom}}{dh}$, where $K$ is interfacial stiffness, $P_{nom}$ is nominal contact pressure and $h$ is the separation of the contacting surfaces [^R0025]
- $\frac{\pi f G}{c_s}\sqrt{\frac{1}{R^2}-1}$ is the spring-model relation between interface stiffness and reflection, where $f$ is the fundamental frequency, $G$ the shear modulus, $c_s$ the shear wave speed and $R$ the reflection coefficient [^R0025]
- $R = A_1^{solid-solid} / A_1^{solid-air}$, the reflection coefficient as the ratio of reflected fundamental amplitude at a solid-solid interface to that at a solid-air interface [^R0025]

# Practical guidance
- Use interfacial stiffness in static and dynamic analysis of joints and sliding elements, since rough contact reduces overall component stiffness [^R0074]

# Related concepts

- [contact acoustic nonlinearity](/rate_temperature/contact-acoustic-nonlinearity.md)
- [contact stiffness](/tribology/contact-stiffness.md)
- [contact stress](/tribology/contact-stress.md)
- [pitch-catch reflection configuration](/testing_characterisation/pitch-catch-reflection-configuration.md)
- [rough contact](/plasticity/rough-contact.md)
- [ultrasonic reflection coefficient](/testing_characterisation/ultrasonic-reflection-coefficient.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 44, 45, 154, 155
[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 2, 3, 6
