---
type: Equipment
title: gated amplifier
description: Amplifier that operates only while a gate signal is present, allowing high burst power at low average power and low noise.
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

Amplifier that operates only while a gate signal is present, allowing high burst power at low average power and low noise.

# Key facts

- A gated amplifier allows high burst power while keeping averaged power very low because the duty cycle is limited, and its noise is low since it is off when no gate is present.[^R0025]
- Transducer average power dissipation is limited to about 125 mW in burst sinusoidal excitation; exceeding it can overheat the element or depolarise it.[^R0025]
- Example: a 10-cycle 1 MHz burst repeated 50 times per second amplified to 500 V into 50 ohm gives duty cycle 0.05 percent and average power about 0.31 W.[^R0025]

# Equations

- $\text{Duty cycle}=\text{Burst width (s)}\times\text{Repetition rate (Hz)}\times 100\%$ — Fraction of time the transducer is excited[^R0025]
- $P_{average}=\text{Duty cycle}\times P_{rms}$ — Average power from duty cycle and RMS burst power P_rms[^R0025]

# Related concepts

- [harmonic distortion](/testing_characterisation/harmonic-distortion.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 61, 63
