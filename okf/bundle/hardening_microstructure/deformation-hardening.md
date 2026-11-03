---
type: Phenomenon
title: deformation hardening
description: Deformation hardening is the increase of flow stress with plastic deformation, split into isotropic, latent (anisotropic) and texture contributions, which can locally resist punch penetration.
tags:
- deformation hardening
- flow stress
- isotropic hardening
- latent hardening
- texture hardening
- punch penetration
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0511
  resource: /references/R0511.md
  title: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation hardening is the increase of flow stress with deformation. The total hardening is split into isotropic strain hardening, latent (anisotropic) hardening and texture hardening. In the punch context, compression of the material under the punch causes local strengthening that resists further penetration.

# Key facts

### Contributions
- Total hardening splits into isotropic strain hardening (change of s0), latent hardening (change of the anisotropy parameters) and texture hardening (change of f(g)) [^R0407].
- Latent hardening is often small compared with isotropic hardening [^R0407].
- Each contribution may be negative, giving softening such as the Bauschinger effect [^R0407].

### Effect in punching
- Punch penetration compresses the material under the punch, causing deformation hardening [^R0511].
- This hardening raises the resistance to penetration [^R0511].
- At small clearances, the hardening moves the crack onto softer material farther from the punch edge [^R0511].

# Equations
No equations are given in the source notes.

# Practical guidance
- At small clearances, expect the fracture location to shift away from the punch edge onto softer material because of deformation hardening under the punch [^R0511].

# Related concepts

- [taylor model](/plasticity/taylor-model.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [smooth-sheared zone](/quality_defects/smooth-sheared-zone.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 73
[^R0511]: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal (2006), p. 2
