---
type: Phenomenon
title: elastic contact
description: Hertzian elastic deformation of individual asperity microcontacts; for a boundary-film-coated interface, friction in this regime is dominated by shearing of the film between asperities.
tags: []
sources:
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hertzian elastic deformation of individual asperity microcontacts; for a boundary-film-coated interface, friction in this regime is dominated by shearing of the film between asperities.

# Key facts

- Due to the low frictional resistance of the easily sheared boundary film, the tangential traction is assumed to have negligible influence on the normal contact pressure, so the Hertz pressure distribution applies.[^R0078]
- In the elastic regime frictional resistance is primarily due to shearing of the boundary film between opposing asperities.[^R0078]
- Elastic asperity contacts occur only when the local interference is below the critical value deltac/R = (9 pi^2/4)(H/E)^2, about 0.011 for the reported material properties.[^R0078]

# Equations

- $p(\zeta)=p_0\left[1-(\zeta/r)^2\right]^{1/2}$ — Hertzian contact pressure at radial position zeta within contact radius r, with peak pressure p0.[^R0078]
- $p_0=\frac{2Er}{\pi R}$ — Peak Hertz pressure; E effective elastic modulus, r contact radius, R asperity radius of curvature.[^R0078]

# Related concepts

- [asperity contact](/process_design_simulation/asperity-contact.md)
- [boundary film shear strength](/tribology/boundary-film-shear-strength.md)
- [hertzian contact](/plasticity/hertzian-contact.md)

[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 1, 4, 7
