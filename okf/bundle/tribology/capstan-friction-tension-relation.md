---
type: Model
title: capstan friction tension relation
description: Tension in a sheet sliding around a curved tool increases exponentially with the angle of wrap, with the increase independent of tool radius.
tags: []
sources:
- id: R0561
  resource: /references/R0561.md
  title: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tension in a sheet sliding around a curved tool increases exponentially with the angle of wrap, with the increase independent of tool radius.

# Key facts

- The change of tension over a sliding arc depends only on the friction coefficient and angle of wrap, not on the tool curvature, although the contact pressure does depend on the radius.[^R0561]
- The relation holds only if the material slides in one direction between the two points and the surface has no point of inflection.[^R0561]

# Equations

- $T_{1k} = T_{1j}\exp(\mu\theta_{jk})$ — Tension at point k from tension at point j; mu friction coefficient, theta_jk angle turned through between the points.[^R0561]

# Related concepts

- [friction](/tribology/friction.md)
- [forming tension in sheet](/plasticity/forming-tension-in-sheet.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6, 7
