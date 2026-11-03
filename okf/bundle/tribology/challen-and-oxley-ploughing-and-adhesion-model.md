---
type: Model
title: challen and oxley ploughing and adhesion model
description: 2D plane strain friction model combining ploughing and adhesion, adapted to 3D contact patches via an effective attack angle.
tags: []
sources:
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

2D plane strain friction model combining ploughing and adhesion, adapted to 3D contact patches via an effective attack angle.

# Key facts

- The Challen and Oxley model accounts for combined ploughing and adhesion in a 2D plane strain expression; a shape factor of 0.8 was found by Hokkirigawa and Kato to adapt it to 3D indenters.[^R0470]

# Equations

- $\theta_{eff}=\arctan\left(\frac{2\delta}{\chi\,a\,b\sqrt{(b\cos\phi)^2+(a\sin\phi)^2}}\right)$ — Effective attack angle of a contact patch: delta indentation depth, a and b ellipse semi-axes, phi angle, chi shape factor (0.8).[^R0470]

# Related concepts

- [boundary lubrication](/tribology/boundary-lubrication.md)
- [ploughing friction](/tribology/ploughing-friction.md)
- [adhesion friction](/tribology/adhesion-friction.md)

[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 4
