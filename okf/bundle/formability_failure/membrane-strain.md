---
type: Phenomenon
title: membrane strain
description: Stretching-dominated deformation in ISF modelled by membrane analysis, regarded as the primary deformation mechanism.
tags: []
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stretching-dominated deformation in ISF modelled by membrane analysis, regarded as the primary deformation mechanism.

# Key facts

- Stretching leading to membrane strain is widely reported as the primary deformation mechanism in ISF, analysed by membrane theory for a small plastic zone around the tool.[^R0405]
- Flat surfaces are plane strain stretching, rotationally symmetric surfaces are plane strain stretching, and corners are equal biaxial stretching in the membrane model.[^R0405]

# Equations

- $\frac{d\delta_\theta}{dr}+\delta_\phi-\delta_\theta/r+\mu_\phi\delta t/t\,\sin\alpha+\delta_\phi\,\frac{dt}{t\,dr}=0$ — Meridional equilibrium of the membrane model of SPIF: circumferential stress delta_theta, meridional stress delta_phi, sheet thickness t, radial coordinate r, wall angle alpha and friction coefficient mu_phi.[^R0405]
- $\frac{\delta t}{t}+\frac{\delta_\phi}{r_1}+\frac{\delta_\theta}{r_z}=0$ — Thickness-direction relation in the membrane model, with r_1 the meridian curvature radius (the tool radius) and r_z the normal radius at the z-axis intersection.[^R0405]

# Related concepts

- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [through thickness shear](/formability_failure/through-thickness-shear.md)
- [bending under tension](/formability_failure/bending-under-tension.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 126, 127, 131
