---
type: Operation
title: plane strain tension
description: Tension test with zero transverse strain in the central region of a wide specimen, used to characterise stress-strain behaviour.
tags: []
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tension test with zero transverse strain in the central region of a wide specimen, used to characterise stress-strain behaviour.

# Key facts

- The plane strain condition holds in the central region because the specimen is wide relative to its height, and transitions toward uniaxial tension at the free edges.[^R0302]
- Finite element analysis showed the plane strain tension stress-strain curve is accurate up to 15 % tensile strain, while the clamp slip makes the measured curve about 2 % lower at 22 % strain.[^R0302]

# Equations

- $R=\frac{\varepsilon_y}{\varepsilon_z}=-\frac{\varepsilon_y}{\varepsilon_x+\varepsilon_y}$ — Lankford R-value: ratio of width to thickness plastic strain; R of DC06 is about 2.5.[^R0302]

# Related concepts

- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [r-value](/plasticity/r-value.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 40, 47, 50, 63
