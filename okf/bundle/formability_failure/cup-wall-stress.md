---
type: Property
title: cup wall stress
description: Hoop-direction-free radial stress transmitted through the cup wall during deep drawing; the wall must stay below its load-carrying capacity.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hoop-direction-free radial stress transmitted through the cup wall during deep drawing; the wall must stay below its load-carrying capacity.

# Key facts

- Cup wall stress is sigma_phi = sigma_ri exp(mu pi/2), so friction over a quarter wrap around the die corner increases the wall stress.[^R0412]
- Strain hardening causes radial stress to rise to a peak and then fall as the flange shrinks, because the flow stress increases while the flange radius decreases.[^R0412]

# Equations

- $\sigma_{\phi} = \frac{1}{\eta}\left[\bar{\sigma}\ln\frac{R}{r_i} + \frac{\mu B}{\pi R t}\right]\exp\left(\frac{\mu\pi}{2}\right)$ — cup wall stress with strain hardening and friction; sigma-bar average flow stress, R current flange radius, ri punch radius, mu friction, B blank holder force, t thickness, eta efficiency factor[^R0412]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [friction](/tribology/friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 229, 230, 231, 233
