---
type: Model
title: hertzian contact
description: Classical elastic contact theory for smooth curved bodies that gives contact area and semi-elliptical pressure distribution from elastic modulus and radius.
tags:
- contact mechanics
- elastic contact
- hertz
- asperity
- adhesion
- pressure distribution
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0026
  resource: /references/R0026.md
  title: Wear Patterns and Laws of Wear - A Review
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hertzian contact is the classical elastic contact theory for smooth curved solids, most often applied to a sphere pressed against a plane. It predicts the contact area and the normal pressure distribution from the elastic modulus and the geometric radius of the bodies. In the sheet metal and tribology context it is used for each elastic asperity microcontact.

# Key facts
- Macro scale: adhesion is often negligible, so Hertzian mechanics can estimate the contact area. At nano scale, JKR or DMT models are used instead. [^R0020]
- The Hertzian contact area is computed from the elastic modulus and geometric radius of the contacting bodies. [^R0020]
- The classical Hertz solution gives the normal pressure distribution of an elastic spherical asperity contact. [^R0078]
- The normal pressure is semi-elliptically distributed over the circular contact area, so the maximum pressure and wear depth occur at the centre. [^R0026]
- The Hertz load fraction transmitted through an elastic microcontact equals two thirds of pi r^2 times the peak pressure. [^R0078]

# Equations
- Load carried by one elastic microcontact: $\Delta L_e=\frac{2}{3}\pi r^2 p_0$, where $\Delta L_e$ is the load on one elastic microcontact, $r$ is the contact radius, and $p_0$ is the peak Hertz pressure. [^R0078]

# Related concepts

- [real contact area](/tribology/real-contact-area.md)
- [adhesion in friction](/plasticity/adhesion-in-friction.md)
- [wear profile](/testing_characterisation/wear-profile.md)
- [fretting](/tribology/fretting.md)
- [elastic contact](/plasticity/elastic-contact.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 5, 11
[^R0026]: Wear Patterns and Laws of Wear - A Review (2006), p. 6
[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 1, 4
