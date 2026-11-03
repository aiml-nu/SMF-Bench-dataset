---
type: Model
title: fractal surface topography
description: Description of rough engineering surfaces as self-affine fractals using the Weierstrass-Mandelbrot function, with fractal dimension and roughness scaling parameters controlling multiscale roughness.
tags: []
sources:
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Description of rough engineering surfaces as self-affine fractals using the Weierstrass-Mandelbrot function, with fractal dimension and roughness scaling parameters controlling multiscale roughness.

# Key facts

- Engineering surfaces are self-affine and their roughness cannot be captured by single-scale or scale-separated statistical models; fractal geometry with non-integer dimension describes roughness across magnifications.[^R0078]
- The modified Weierstrass-Mandelbrot function uses a fractal dimension D between 2 and 3, a height-scaling parameter G called fractal roughness, and a frequency scaling factor gamma typically set to 1.5.[^R0078]
- The highest spatial frequency index is set by the lower cut-off wavelength Lc, since fractal geometry is not valid at atomic scales.[^R0078]
- In the reported simulation the fractal surface had profile length 0.2 micrometre, D = 2.4, G = 4.22e-12 m, and an rms roughness of 2.83 nm.[^R0078]

# Equations

- $z(x,y)=L\left(\frac{G}{L}\right)^{D-2}(\ln\gamma)^{1/2}\sum_{m=1}^{M}\sum_{n=0}^{n_{max}}\gamma^{(D-3)n}\{\cos\phi_{m,n}-\cos[\ldots]\}$ — Modified Weierstrass-Mandelbrot fractal surface height; L profile length, G fractal roughness, D fractal dimension, gamma frequency scaling factor, M number of directional ridges, phi random phase, n spatial frequency index.[^R0078]

# Related concepts

- [fractal dimension](/process_design_simulation/fractal-dimension.md)
- [asperity contact](/process_design_simulation/asperity-contact.md)

[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 2, 3, 4, 7
