---
type: Model
title: embedded profile for joint roughness interface element
description: Variational interface finite element that embeds indenter shape or roughness in the normal gap without fine meshing, allowing a nominally flat FE interface to represent rough or curved contacts.
tags: []
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Variational interface finite element that embeds indenter shape or roughness in the normal gap without fine meshing, allowing a nominally flat FE interface to represent rough or curved contacts.

# Key facts

- The MPJR interface element approximates the indenter as flat and adds the true profile as a point-wise elevation correction to the normal gap, avoiding explicit fine discretisation of roughness.[^R0024]
- Unilateral contact is enforced by a penalty approach, and tangential response uses a regularised Coulomb friction law.[^R0024]
- The MPJR framework was validated against boundary element results and experiments for contact without wear and has been applied to viscoelastic ironing and contact-induced fracture.[^R0024]

# Equations

- $g_n^* = \Delta u_n + h^* + w = g_n + h^*$ — Corrected normal gap: relative normal displacement plus profile correction h* plus wear depth w[^R0024]

# Related concepts

- [penalty method](/process_design_simulation/penalty-method.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [contact pressure](/tribology/contact-pressure.md)
- [weierstrass mandelbrot profile](/tribology/weierstrass-mandelbrot-profile.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 1, 2, 4, 5
