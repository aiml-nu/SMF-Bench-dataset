---
type: Operation
title: indentation by flat die
description: Plane indentation of a block by a flat rigid die; the uniform die pressure in the anisotropic case depends on the anisotropy and on the orientation of the anisotropy axes.
tags: []
sources:
- id: R0136
  resource: /references/R0136.md
  title: The theory of plane plastic strain for anisotropic metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plane indentation of a block by a flat rigid die; the uniform die pressure in the anisotropic case depends on the anisotropy and on the orientation of the anisotropy axes.

# Key facts

- Indentation cannot begin until the plastic zone spreads far enough to include the two velocity characteristics from a die edge to the free surface, assuming elastic strains are neglected.[^R0136]
- With the axes of anisotropy at angle gamma to the surface, the pressure on the die is uniform; for c = 0 it reduces to Prandtl's formula with a value of 2 tau (1 + pi/2).[^R0136]
- For positive c the die pressure is less than 2T(1 + pi/2), and for negative c it is greater; the pressure is the same for orientations gamma and pi/2 minus gamma.[^R0136]

# Equations

- $\frac{P}{2T} = \left(\frac{\pi}{2}-\gamma\right)\ldots + E$ — Approximate die pressure P in terms of anisotropy angle gamma and complete elliptic integral E; the exact form is partly garbled in the source, so only its structure is recorded.[^R0136]
- $E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\,d\theta$ — Complete elliptic integral of the second kind, with modulus k^2 related to c; tabulated for finite anisotropy.[^R0136]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [anisotropy](/plasticity/anisotropy.md)
- [characteristics](/plasticity/characteristics.md)

[^R0136]: The theory of plane plastic strain for anisotropic metals (1949), p. 8, 9
