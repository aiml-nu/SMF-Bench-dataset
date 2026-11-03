---
type: Phenomenon
title: strain hardening in steady-state forming
description: Accumulated equivalent strain is transported along streamlines; annealing is neglected because deformation under rolls is short.
tags: []
sources:
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Accumulated equivalent strain is transported along streamlines; annealing is neglected because deformation under rolls is short.

# Key facts

- Annealing is neglected during rolling because the deformation time under the rolls is short; dynamic recrystallisation generally does not occur then, and recrystallisation mainly happens between passes or during cooling.[^R0580]
- Equivalent strain satisfies a transport equation along the flow, with a prescribed value on the entry section and zero normal gradient elsewhere.[^R0580]

# Equations

- $K(\bar\varepsilon,T)=K_1(1+a\bar\varepsilon)^n\exp(\beta/T)$ — Strain-hardening and temperature-dependent consistency; K1 and a experimental constants, bar-epsilon equivalent strain, n hardening exponent, beta temperature constant.[^R0580]

# Related concepts

- [viscoplastic power law](/rate_temperature/viscoplastic-power-law.md)
- [thermal coupling in steady-state forming](/rate_temperature/thermal-coupling-in-steady-state-forming.md)

[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 15, 16
