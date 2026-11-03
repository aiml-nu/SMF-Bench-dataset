---
type: Model
title: strain transformation
description: Method for finding normal and shear strains on axes rotated by an angle, using direction cosines in the same form as stress transformation, applied under plane strain.
tags: []
sources:
- id: R0071
  resource: /references/R0071.md
  title: Strain Transformation equations
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Method for finding normal and shear strains on axes rotated by an angle, using direction cosines in the same form as stress transformation, applied under plane strain.

# Key facts

- Strain transformation equations for plane strain are analogous to plane stress transformation equations, so the stress transformation approach can be reused for strains.[^R0071]
- Strain transformations are only valid for small strains, because large strains can involve large angle changes.[^R0071]
- At a point in a body, the principal stress and principal strain have the same direction.[^R0071]

# Equations

- $\varepsilon_{\theta}=\frac{\varepsilon_x+\varepsilon_y}{2}+\frac{\varepsilon_x-\varepsilon_y}{2}\cos 2\theta+\frac{\gamma_{xy}}{2}\sin 2\theta$ — Normal strain on a plane rotated by angle theta; epsilon_x, epsilon_y are normal strains, gamma_xy is engineering shear strain.[^R0071]
- $\frac{\gamma_{\theta}}{2}=-\frac{\varepsilon_x-\varepsilon_y}{2}\sin 2\theta+\frac{\gamma_{xy}}{2}\cos 2\theta$ — Shear strain on the rotated plane; gamma_theta is the transformed engineering shear strain at angle theta.[^R0071]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [principal strain](/plasticity/principal-strain.md)
- [mohr circle for strain](/plasticity/mohr-circle-for-strain.md)

[^R0071]: Strain Transformation equations (), p. 1, 2, 3, 4
