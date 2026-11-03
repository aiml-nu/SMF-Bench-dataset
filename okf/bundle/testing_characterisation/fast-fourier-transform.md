---
type: Operation
title: fast fourier transform
description: Method converting the windowed time signal to a spectrum to read fundamental and harmonic amplitudes; zero-padding does not add true frequency resolution.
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

Method converting the windowed time signal to a spectrum to read fundamental and harmonic amplitudes; zero-padding does not add true frequency resolution.

# Key facts

- A 15-cycle target signal sampled at 2 ns resolution gives about 10000 points and 50 kHz frequency resolution, enough to resolve the fundamental and third harmonic.[^R0025]
- Zero-padding only interpolates the spectrum and does not improve true frequency resolution, so it was not applied.[^R0025]

# Related concepts

- [window function](/testing_characterisation/window-function.md)
- [signal truncation](/testing_characterisation/signal-truncation.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 130
