---
type: Operation
title: frequency domain analysis
description: Steady-state harmonic response analysis at specified frequencies for linear structures, with complex-valued loads and results.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Steady-state harmonic response analysis at specified frequencies for linear structures, with complex-valued loads and results.

# Key facts

- Frequency domain results are complex; plotting real(u) gives response at zero phase, imag(u) at 90 degrees phase, abs(u) the amplitude and arg(u) the phase angle.[^R0077]
- Result quantities that are nonlinear in displacement, such as principal stresses, are not harmonic and their amplitude and phase are unreliable.[^R0077]
- Time history can be obtained from frequency results by a Frequency to Time FFT step if the frequencies are multiples of one fundamental frequency.[^R0077]

# Related concepts

- [harmonic perturbation](/process_design_simulation/harmonic-perturbation.md)
- [modal superposition](/process_design_simulation/modal-superposition.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 42, 43, 44
