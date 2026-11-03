---
type: Equation
title: upper and lower control limit for load signal
description: Control band around the mean crank-angle load profile set as a fraction of the mean; exceedance triggers an operator warning.
tags: []
sources:
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Control band around the mean crank-angle load profile set as a fraction of the mean; exceedance triggers an operator warning.

# Key facts

- Limits are set at the mean load profile plus and minus a fraction alpha of the mean, where alpha is set by operator experience and typically ranges from 10 to 20 percent.[^R0484]
- With alpha equal to 0.2, the control panel raises continuous alarms for normal variability, so operators tend to increase alpha, causing false positives.[^R0484]

# Equations

- $LCL = L_r(\theta)(1-\alpha) < L_r(\theta) < L_r(\theta)(1+\alpha) = UCL$ — Control band for right load signal L_r at crank angle theta; alpha is the allowed fractional deviation from the mean profile[^R0484]

# Related concepts

- [local load sensing](/testing_characterisation/local-load-sensing.md)
- [false positive alarm](/testing_characterisation/false-positive-alarm.md)
- [bottom dead centre position](/process_design_simulation/bottom-dead-centre-position.md)

[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 13, 14
