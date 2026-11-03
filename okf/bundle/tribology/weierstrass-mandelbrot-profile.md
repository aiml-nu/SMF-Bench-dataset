---
type: Model
title: weierstrass mandelbrot profile
description: Fractal roughness model built as a sum of cosine harmonics with decreasing amplitude and increasing wavelength reduction, used as a rough indenter surface.
tags: []
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fractal roughness model built as a sum of cosine harmonics with decreasing amplitude and increasing wavelength reduction, used as a rough indenter surface.

# Key facts

- Harmonic amplitude decreases with the fractal dimension D (1 <= D <= 2) and the harmonic index; the sum uses scale factor gamma greater than 1.[^R0024]
- Simulated WM profiles used D = 1.75, gamma = 5, largest wavelength 2 mm, and amplitudes g0 of 0.1 mm and 0.5 mm.[^R0024]
- Reducing the number of harmonics from 10 to 1 decreased the predicted wear rate, and the effect was more pronounced for the larger amplitude profile.[^R0024]

# Equations

- $h^* = g_0 \sum_{n_w=0}^{\infty} \gamma^{(D-2) n_w} \cos\left(\frac{2\pi \gamma^{n_w} \chi}{\lambda_0}\right)$ — Weierstrass-Mandelbrot elevation; g0 largest amplitude, gamma scale factor, D fractal dimension, lambda0 largest wavelength, chi coordinate along interface[^R0024]

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 10, 11, 15
