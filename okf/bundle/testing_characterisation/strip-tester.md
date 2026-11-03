---
type: Equipment
title: strip tester
description: Flat strip friction tester in which a strip is pulled between clamping jaws.
tags: []
sources:
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flat strip friction tester in which a strip is pulled between clamping jaws.

# Key facts

- Jaw misalignment must be small relative to the strip roughness depth (about 1 µm for mill-finished aluminium) to avoid uneven pressure.[^R0459]
- The relative pressure variation over the jaws from the squeezing effect is about 6 mu D/L, with D the pivot distance and L the jaw length.[^R0459]
- The maximum pressure is limited by the sheet yield: for t=0.8 mm, L=50 mm, sigma_max=160 MPa and mu=0.16 it is only about 8 MPa.[^R0459]
- Friction coefficient was found roughly proportional to inverse jaw length, while jaw width had no effect.[^R0459]

# Equations

- $\frac{\Delta P}{P}=6\,\mu\,\frac{D}{L}$ — Relative pressure variation across jaws due to tilting by friction; mu friction coefficient, D pivot-to-jaw-surface distance, L jaw length.[^R0459]
- $P_{max}=\frac{2\,\sigma_{max}\,t}{\mu\,L}$ — Maximum strip-surface pressure set by allowable pulling stress; sigma_max allowable stress, t strip thickness, L jaw length, mu friction coefficient.[^R0459]

# Related concepts

- [friction in deep drawing](/tribology/friction-in-deep-drawing.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [rotating friction tester](/testing_characterisation/rotating-friction-tester.md)

[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 56, 57, 61
