---
type: Model
title: GYS yield function
description: A generalized yield surface model for isotropic pressure-insensitive metals with differing tension, compression and shear yield strengths; it can emulate Hosford-type surfaces but is not guaranteed convex for all coefficients.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A generalized yield surface model for isotropic pressure-insensitive metals with differing tension, compression and shear yield strengths; it can emulate Hosford-type surfaces but is not guaranteed convex for all coefficients.

# Key facts

- The GYS function is smooth and unique but does not guarantee convexity for all cases; some coefficient ranges give non-convex flow.[^R0043]
- The GYS coefficients c1, c2, c3 are tied to the tension, compression and pure-shear yield stresses, so the coefficient range must be restricted to keep the surface convex.[^R0043]
- In the GYS implementation, when the compression to tension yield ratio falls outside the convexity range, the compression yield is projected onto the nearest convexity limit (0.590 minimum, 1.693 maximum).[^R0043]

# Equations

- $f=c_1\sqrt{3J_2}^{1/2}+c_2\frac{9J_3}{2J_2}+c_3\frac{27\sqrt{3}J_3^2}{4J_2^{5/2}}-\sigma_y$ — GYS yield function written in invariants J2 and J3, with c1,c2,c3 material coefficients and sigma_y the yield stress.[^R0043]
- $c_1=\frac{\sigma_t}{\sqrt{3}\sigma_s},\quad c_2=\frac{1}{2}\left(1-\frac{\sigma_t}{\sigma_c}\right),\quad c_3=1-c_1-c_2$ — Material coefficients in terms of uniaxial tension yield sigma_t, uniaxial compression yield sigma_c and pure-shear yield sigma_s.[^R0043]

# Related concepts

- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [pure-shear yield stress](/plasticity/pure-shear-yield-stress.md)
- [hosford yield function](/plasticity/hosford-yield-function.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 65, 66, 76, 77, 81, 82, 88
