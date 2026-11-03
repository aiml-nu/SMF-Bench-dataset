---
type: Model
title: polar effective plastic strain
description: The PEPS technique plots effective plastic strain on a polar diagram versus strain-path ratio, giving a formability measure that is largely insensitive to strain path and does not depend on the flow curve.
tags: []
sources:
- id: R0292
  resource: /references/R0292.md
  title: 'Numerical assessment of residual formability in sheet metal products: Towards design for sustainability'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The PEPS technique plots effective plastic strain on a polar diagram versus strain-path ratio, giving a formability measure that is largely insensitive to strain path and does not depend on the flow curve.

# Key facts

- PEPS is strain-path independent and so provides a foundation for residual formability analysis across multiple forming stages.[^R0292]
- The PEPS approach is robust to changes in strain path and does not depend on the flow curve or on any saturation or softening in the material model.[^R0292]
- In the PEPS diagram the angle theta is defined as arctan of beta, the ratio of the minor to major principal strain rates, measured from the vertical axis.[^R0292]
- In the PEPS approach the circle through the end point of an effective strain vector is the starting locus for the next vector, so a circular sector of incremental deformation is removed from the original formability after each deformation.[^R0292]

# Equations

- $\beta = \frac{\dot{\varepsilon}_2(t)}{\dot{\varepsilon}_1(t)}$ — Strain-path ratio: ratio of the minor principal strain rate to the major principal strain rate at time t.[^R0292]
- $\theta = \arctan(\beta)$ — Polar angle of the PEPS diagram, measured from the vertical axis.[^R0292]
- $\bar{\varepsilon}_p(t) = \frac{1+r_m}{\sqrt{1+2r_m}} \int_0^t \sqrt{\dot{\varepsilon}_1^2(t') + \dot{\varepsilon}_2^2(t') + \frac{2r_m}{1+r_m}\dot{\varepsilon}_1(t')\dot{\varepsilon}_2(t')}\,dt'$ — Effective plastic strain as a time integral of principal strain rates, where r_m is the plastic anisotropy (Lankford coefficient) and epsilon_dot_1, epsilon_dot_2 are principal strain rates.[^R0292]
- $A_0 - \bar{\varepsilon}_p\left(3\frac{\pi}{8}\right)$ — Residual area after deformation: original area minus the effective plastic strain contribution over the angular sector of width 3pi/8.[^R0292]

# Related concepts

- [residual formability](/formability_failure/residual-formability.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain path](/formability_failure/strain-path.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0292]: Numerical assessment of residual formability in sheet metal products: Towards design for sustainability (2016), p. 2, 3, 4
