---
type: Phenomenon
title: barkhausen noise
description: Barkhausen noise is a magnetic emission from irreversible motion of magnetic domain walls, used as a cheap, portable non-destructive indicator of residual stress and microstructure.
tags:
- barkhausen noise
- magnetic nde
- residual stress
- domain walls
- magnetostriction
- non-destructive testing
sources:
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Barkhausen noise is the electromagnetic signal produced when magnetic domain walls move irreversibly under an applied field. It is recorded as an emf in probe coils and depends on the domain structure, which is sensitive to stress and microstructure. Magnetic methods of this kind are cheap, portable non-destructive techniques for residual stress measurement in magnetostrictive materials.[^R0309][^R0311]

# Key facts

### Signal origin
- Barkhausen emission is recorded as an emf proportional to the rate of change of magnetic moment as domain walls move in probe coils.[^R0309]
- Barkhausen noise arises from irreversible domain wall movement under magnetic field.[^R0311]
- Domain wall pinning sites include dislocations, second phases and grain boundaries.[^R0311]

### Sensitivity and practical limits
- The noise depends on the domain distribution and hence on stress.[^R0311]
- Magnetic methods are cheap and portable non-destructive residual stress measurement methods.[^R0309]
- Relating magnetic parameters to stress needs calibration, because texture, phase, alloying, plastic strain and geometry also affect the response.[^R0311]
- Martensite is largely insensitive to stress in Barkhausen measurements.[^R0311]

# Practical guidance
- Calibrate the magnetic parameters against known stress before relying on them for stress values, since texture, phase, alloying, plastic strain and geometry all influence the response.[^R0311]
- Do not expect a useful stress response from martensitic regions, as they are largely insensitive to stress in Barkhausen measurements.[^R0311]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [magnetostriction](/testing_characterisation/magnetostriction.md)

[^R0309]: Analysis of residual stresses (2012), p. 6
[^R0311]: Residual stress and its role in failure (2007), p. 16, 17, 18
