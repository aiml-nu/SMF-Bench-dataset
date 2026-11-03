---
type: Test Method
title: pin measurement of contact stress
description: Two instrumented pins flush with the die surface, one normal and one inclined, separate normal and shear contact stresses from measured forces.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Two instrumented pins flush with the die surface, one normal and one inclined, separate normal and shear contact stresses from measured forces.

# Key facts

- One pin is oriented normal to the die surface and the other at an angle such as 30 degrees, so the two measured axial forces give two equations in normal stress and shear stress.[^R0317]
- Friction between the pin and its bore reduces the force reaching the transducer; a pin-bore friction coefficient of 0.4 was used in measurements.[^R0317]
- Shear stress is harder to measure than normal stress with pins because the inclined pin also senses the normal stress, which is several times larger than the shear stress.[^R0317]

# Equations

- $\sigma_n = \frac{\mu F_\alpha + F_n(\tan\alpha + \mu)}{\pi r^2[\tan\alpha(1-\mu^2)+2\mu]}$ — Normal contact stress from forces Fn (normal pin), F_alpha (inclined pin), pin-bore friction mu, inclination alpha and pin radius r[^R0317]
- $\tau = \frac{F_\alpha - F_n(1-\mu\tan\alpha)}{\pi r^2[\tan\alpha(1-\mu^2)+2\mu]}$ — Shear contact stress from the same forces, pin-bore friction mu, inclination alpha and pin radius r[^R0317]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [friction factor](/tribology/friction-factor.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 164, 165, 166
