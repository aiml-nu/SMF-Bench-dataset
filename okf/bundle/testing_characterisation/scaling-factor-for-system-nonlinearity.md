---
type: Operation
title: scaling factor for system nonlinearity
description: Procedure to estimate the system harmonic at high power by scaling the low-power or solid-air harmonic and subtracting it from the measured third harmonic to isolate contact nonlinearity.
tags: []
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

Procedure to estimate the system harmonic at high power by scaling the low-power or solid-air harmonic and subtracting it from the measured third harmonic to isolate contact nonlinearity.

# Key facts

- The scaling factor Ca is the ratio of measured A3 to measured A1 at low power on the solid-solid interface; the system harmonic at high power is estimated as Ca times A1 at high power.[^R0025]
- Cb is the ratio of solid-air A3 at high power to solid-air A3 at low power, used to correct for incident amplitude.[^R0025]
- The contact harmonic equals the measured high-power third harmonic minus the estimated system harmonic; combining Ca and Cb gives the best estimate, with contact harmonic approaching zero at solid-air zero-stress.[^R0025]

# Equations

- $C_a = \frac{A_3^{measured}|_{low-power\ contact}}{A_1^{measured}|_{low-power\ contact}}$ — Ratio of third to fundamental amplitude at low power on solid-solid interface, used as scaling factor.[^R0025]
- $A_3^{contact} = A_3^{measured}|_{high-power\ contact} - A_3^{system}|_{high-power\ contact}$ — Contact harmonic is measured high-power third harmonic minus estimated system harmonic.[^R0025]

# Related concepts

- [system built-in nonlinearity](/testing_characterisation/system-built-in-nonlinearity.md)
- [third harmonic generation at contact interface](/hardening_microstructure/third-harmonic-generation-at-contact-interface.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 168, 169, 170, 171, 172, 173
