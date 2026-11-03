---
type: Model
title: asperity mechanics
description: Model of blunt asperities flattening under load; flats form until subsurface yields, with a ratio of flat half-width to radius set by plastic yielding.
tags: []
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Model of blunt asperities flattening under load; flats form until subsurface yields, with a ratio of flat half-width to radius set by plastic yielding.

# Key facts

- Asperity flattening by a smooth surface resembles a Brinell indentation; the mean stress on a flat of radius a from a Hertzian-type punch loading is about 3 times the uniaxial compressive flow stress.[^R0022]
- Asperities flatten until subsurface stress reaches about 1.1 times the flow stress; for a six-neighbour array the flat half-width ratio b/a is about 0.28 to 0.485, averaged to about 0.38.[^R0022]
- Grooves in a soft surface may remain after heavy loading (Moore effect), while other tests with coarser grooves showed the grooves nearly disappeared, so the outcome seems to depend on groove size and stress geometry.[^R0022]

# Equations

- $3Y(2)(\pi a^2)=6\{\frac{\pi}{6}\cdot\ldots\}$ — Force balance for asperity flat area; Y uniaxial compressive flow stress, a flat radius (garbled in source, see text for the derivation of b/a=0.28).[^R0022]

# Related concepts

- [gross plastic deformation](/tribology/gross-plastic-deformation.md)
- [hardness](/testing_characterisation/hardness.md)
- [wear rate](/tribology/wear-rate.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 44, 45, 46, 49, 51
