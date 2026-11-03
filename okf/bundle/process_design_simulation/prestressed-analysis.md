---
type: Operation
title: prestressed analysis
description: Analysis sequence in which a static preload state is computed first and then used to shift eigenfrequencies or linearize a frequency response.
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

Analysis sequence in which a static preload state is computed first and then used to shift eigenfrequencies or linearize a frequency response.

# Key facts

- Prestress causes stress stiffening that shifts natural frequencies, which can significantly change the frequency response near load frequencies close to natural frequencies.[^R0077]
- A prestressed frequency domain analysis linearizes around the current state, including the contact state if contact is present in the prestress step.[^R0077]

# Related concepts

- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)
- [harmonic perturbation](/process_design_simulation/harmonic-perturbation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 39, 43
