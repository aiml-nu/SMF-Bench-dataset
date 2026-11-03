---
type: Model
title: elastic-plastic bending moment
description: Beam-theory model of sheet bending with plane sections and elastic-perfectly plastic material, giving moment-curvature relations and springback after unloading.
tags:
- bending
- springback
- elastic-plastic
- moment-curvature
- beam theory
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The elastic-plastic bending moment model treats a sheet in pure bending as a beam whose cross sections remain plane, so strain varies linearly with distance from the neutral axis. The material is assumed elastic-perfectly plastic, which gives a linear moment-curvature relation up to yield and a limited moment thereafter. Unloading follows an elastic slope and leaves a permanent curvature, which is the basis for springback [^R0151].

# Key facts

### Kinematics and elastic response
- Assuming plane sections remain plane gives strain proportional to distance from the neutral axis, e_y = -y/r [^R0151].
- Elastic moment is M = -EI/rho, with I the second moment of area; the curve is linear from zero up to the yield moment [^R0151].

### Yield onset
- Yield onset occurs at curvature 1/rho_Y = 2Y/(hE) and the yield moment is M_Y = 2IY/h, where h is the sheet thickness [^R0151].

### Rectangular section, elastic-plastic range
- For a rectangular section of width b and thickness h, the elastic-plastic moment is M = (bh^2/4) Y [1 - (1/3)(y_Y/(h/2))^2] [^R0151].
- This equals M_Y at y_Y = h/2 and reaches 3/2 M_Y in the fully plastic limit y_Y = 0 [^R0151].

### Unloading and springback
- Unloading from a plastic state follows a line parallel to the elastic slope EI, so a permanent curvature 1/R1 remains after release [^R0151].

# Equations
- Moment during loading-unloading: $M = \frac{M_Y}{(1/\rho)_Y}\left[\frac{1}{\rho}-\frac{1}{R_1}\right]$, where $M$ is bending moment, $M_Y$ yield moment, $(1/\rho)_Y$ yield curvature, $1/\rho$ curvature, and $R_1$ radius after unloading [^R0151].
- Rectangular section moment: $M = \frac{b h^2}{4} Y \left[1-\frac{1}{3}\left(\frac{y_Y}{h/2}\right)^2\right]$, where $b$ is width, $h$ thickness, $Y$ yield stress, and $y_Y$ elastic core half-height [^R0151].
- Yield moment: $M_Y = \frac{2 I Y}{h}$, where $I$ is second moment of area, $Y$ yield stress, and $h$ thickness [^R0151].

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield strength](/plasticity/yield-strength.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [fully plastic moment](/plasticity/fully-plastic-moment.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 55, 56, 57, 59, 60
