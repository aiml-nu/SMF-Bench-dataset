---
type: Model
title: michell bearing
description: Non-flat (wedge-shaped) gap where the inlet is higher than the outlet, generating pressure under the straight part of the slider.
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

Non-flat (wedge-shaped) gap where the inlet is higher than the outlet, generating pressure under the straight part of the slider.

# Key facts

- A 1 µm height difference between inlet and outlet of a flat slider raised the calculated pressure by orders of magnitude, especially at low gap heights.[^R0459]
- In a Michell-type wedge the maximum pressure is independent of film thickness, proportional to slider length and inversely proportional to the square of the gap height; the calculated pressure was 20 to 30 MPa at reference conditions.[^R0459]
- The geometry constant Q reaches a maximum of 0.0267 at inlet-to-outlet gap ratio m = 2.2.[^R0459]

# Equations

- $p_{av}=6\,\eta V L Q / h_e^{2}$ — Average wedge pressure; eta lubricant viscosity, V sliding speed, L slider length, Q geometry constant, h_e outlet gap height.[^R0459]
- $Q=\frac{m-1}{m^{2}}\cdot\frac{1}{...}\,[\ldots]$ — Geometry constant as function of m=h_b/h_e (formula 4.5 in source, garbled in extraction; not reproduced).[^R0459]

# Related concepts

- [hydrodynamic pressure in a flat gap](/tribology/hydrodynamic-pressure-in-a-flat-gap.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [entrapped lubricant](/tribology/entrapped-lubricant.md)

[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 105, 106, 114
