---
type: Model
title: resonant circuit discharge current
description: The capacitor discharge through the coil circuit gives a damped sinusoidal current governed by the RLC resonant circuit.
tags: []
sources:
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The capacitor discharge through the coil circuit gives a damped sinusoidal current governed by the RLC resonant circuit.

# Key facts

- Stored capacitor energy is released by closing a high-current switch, producing a highly damped sinusoidal current determined by the equivalent inductance and resistance of the circuit.[^R0432]
- The current frequency is lower than the undamped frequency because of damping, which depends on the circuit resistance and inductance.[^R0432]

# Equations

- $E_C(t)=\tfrac{1}{2}C\,U(t)^2$ — Energy stored in capacitor of capacitance C at charging voltage U(t)[^R0432]
- $I(t)=\frac{U_0}{\omega L}e^{-\beta t}\sin\omega t$ — Damped coil current with initial voltage U0, damping coefficient beta, angular frequency omega, and equivalent inductance L[^R0432]
- $\beta=\frac{R_{rc}}{2L_{rc}},\quad \omega=\sqrt{\omega_0^2-\beta^2},\quad \omega_0=\frac{1}{\sqrt{L_{rc}C}}$ — Damping coefficient beta, damped angular frequency omega and undamped natural frequency omega_0 of the RLC circuit[^R0432]

# Related concepts

- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)
- [magnetic pressure](/plasticity/magnetic-pressure.md)

[^R0432]: Electromagnetic forming: A review (2011), p. 3, 4
