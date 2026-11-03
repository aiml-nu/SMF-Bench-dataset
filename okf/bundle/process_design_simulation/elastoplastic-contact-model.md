---
type: Model
title: elastoplastic contact model
description: Numerical contact model combining elastic and plastic asperity deformation, solved with FFT-based methods, used to compute real contact area of rough surfaces.
tags: []
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical contact model combining elastic and plastic asperity deformation, solved with FFT-based methods, used to compute real contact area of rough surfaces.

# Key facts

- The model uses the von Mises yield criterion and linear hardening with tangent-to-Young's modulus ratio 1.0 in the elastic range and 0.3 in the elastoplastic range.[^R0020]
- Input material data were Young's modulus 210 GPa, Poisson ratio 0.3 and yield strength 448 MPa for AISI 440C stainless steel.[^R0020]

# Equations

- $F_N = \int P(x,y)\, dA$ — Total normal load F_N equals integral of contact pressure P over contact area A[^R0020]
- $h(x,y) = h_0 + g(x,y) + s(x,y) + v(x,y) - \delta$ — Surface gap h equals initial gap h0 plus ball geometry g, surface topography s, combined deformation v, minus nominal approach delta[^R0020]

# Related concepts

- [real contact area](/tribology/real-contact-area.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [hertzian contact](/plasticity/hertzian-contact.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 7, 8
