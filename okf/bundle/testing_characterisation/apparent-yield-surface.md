---
type: Property
title: apparent yield surface
description: The yield surface as detected experimentally after a small offset probing plastic strain, which does not necessarily coincide with the analytical yield surface.
tags: []
sources:
- id: R0102
  resource: /references/R0102.md
  title: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The yield surface as detected experimentally after a small offset probing plastic strain, which does not necessarily coincide with the analytical yield surface.

# Key facts

- In experiments the yield surface is detected after some plastic strain has already occurred, so the apparent yield surface need not coincide with the analytical one.[^R0102]
- Experimental determination of the true yield surface at zero probing strain is impossible; Wu and Yeh noted that about 10 microstrain of plastic strain is needed before yield can be confirmed.[^R0102]
- Increasing the offset probing plastic strain enlarges the detected yield surface along the probing direction and makes its shape sharper; very small offsets bring it closer to the innermost hardening surface.[^R0102]
- Probing from the centre of the yield surface along radial paths gives a less distorted and slightly more expanded surface in the preloading direction than perpendicular probing.[^R0102]

# Equations

- $\bar{\varepsilon}^p = \int \sqrt{\frac{2}{3}\dot{\varepsilon}^p:\dot{\varepsilon}^p}\,dt$ — Equivalent plastic strain definition used for offset probing; in the text the form under proportional loading is given with axial and engineering torsional plastic strain components, the exact integrand is partly garbled in the source.[^R0102]

# Related concepts

- [offset yield stress](/testing_characterisation/offset-yield-stress.md)
- [yield surface evolution](/plasticity/yield-surface-evolution.md)
- [probing path](/testing_characterisation/probing-path.md)

[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 4, 5, 6
