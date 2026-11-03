---
type: Test Method
title: constant stress-rate test
description: A tensile test where the stress is increased at a constant rate, producing staircase stress-strain curves with strain bursts.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A tensile test where the stress is increased at a constant rate, producing staircase stress-strain curves with strain bursts.

# Key facts

- In a true constant stress-rate test at 10 MPa/s the simulated stress-strain curve shows a staircase with five steps, each corresponding to a strain burst.[^R0407]
- Mixed boundary conditions with beta below 1 (pseudoconstant stress-rate) give an initial stress decay followed by an increase to the plateau, with oscillations for large strain.[^R0407]
- A true constant stress-rate test can be done with dead-load machines where weights or water are added programmatically, giving almost perfect staircase steps.[^R0407]
- A conventional testing machine with a weak spring between specimen and grips acts as a soft machine and gives a pseudoconstant stress-rate test, where steps of the staircase always show a stress decrease and oscillations.[^R0407]

# Related concepts

- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)
- [soft testing machine](/testing_characterisation/soft-testing-machine.md)
- [machine effect](/testing_characterisation/machine-effect.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 357, 389, 391
