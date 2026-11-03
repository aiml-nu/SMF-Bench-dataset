---
type: Model
title: strain energy of martensite transformation
description: Elastic strain energy stored when austenite transforms to martensite; it rises rapidly as grain size falls below about 1 um because a single variant is restricted within the grain.
tags: []
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic strain energy stored when austenite transforms to martensite; it rises rapidly as grain size falls below about 1 um because a single variant is restricted within the grain.

# Key facts

- The transformation of fcc austenite to bcc alpha' martensite involves about 36% shear along [110] and an anisotropic volume expansion of about 4.5%.[^R0373]
- When grain size is equal to or smaller than the martensite lath width, variant selection is restricted to one variant, so strain energy cannot be relieved and martensite transformation is suppressed.[^R0373]

# Equations

- $\Delta E_v = \frac{1}{2}\sum_{i}E_i\varepsilon_i^2 \; (\text{in simplified form } \Delta E_v \approx 1276.1 + 562.6\,x/d)$ — Elastic strain energy increase per unit volume; E_i Young's moduli of lattice directions, epsilon_i strains, x martensite lath thickness, d austenite grain size.[^R0373]

# Related concepts

- [austenite stability](/hardening_microstructure/retained-austenite-stability.md)
- [grain refinement](/hardening_microstructure/grain-refinement.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 88, 90, 91
