---
type: Phenomenon
title: ultrasonic reflection coefficient
description: Fraction of incident ultrasound amplitude reflected at an interface; it is zero for complete contact and one for no contact, and it depends on interface stiffness for wavelengths large compared with asperity contacts.
tags: []
sources:
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fraction of incident ultrasound amplitude reflected at an interface; it is zero for complete contact and one for no contact, and it depends on interface stiffness for wavelengths large compared with asperity contacts.

# Key facts

- For two like materials the reflection coefficient R is 0 for complete contact and 1 for no contact (solid-air interface).[^R0074]
- When the ultrasonic wavelength is large compared with the asperity contact size, the reflection is a function of interface stiffness, described by a quasi-static spring model.[^R0074]
- Reflection coefficient depends on frequency while the predicted stiffness should be frequency independent, so the stiffness is averaged over the transducer bandwidth.[^R0074]
- Air has very low acoustic impedance (about 400 Ns/m3) compared with steel (about 47x10^6 Ns/m3), so an air gap acts as a near-total reflector.[^R0074]

# Equations

- $R=\left(\frac{1}{1+\frac{\omega z}{2K}}\right)^{2}$ — Reflection coefficient R from spring model; K is interfacial stiffness, z is acoustic impedance of the material on either side, omega is angular frequency of the ultrasound. Holds for longitudinal and shear waves with their respective speeds.[^R0074]

# Related concepts

- [interfacial stiffness](/testing_characterisation/interfacial-stiffness.md)
- [acoustic impedance](/testing_characterisation/acoustic-impedance.md)
- [spring model](/testing_characterisation/spring-model.md)

[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 4, 5
