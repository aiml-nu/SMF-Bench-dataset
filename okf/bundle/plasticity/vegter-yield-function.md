---
type: Model
title: vegter yield function
description: Plane-stress isotropic yield description built by Bezier interpolation through four reference points (pure shear, uniaxial, plane strain, equi-biaxial); assumes tension-compression symmetry and is limited to sheet metal plane stress.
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

Plane-stress isotropic yield description built by Bezier interpolation through four reference points (pure shear, uniaxial, plane strain, equi-biaxial); assumes tension-compression symmetry and is limited to sheet metal plane stress.

# Key facts

- The Vegter model uses four reference points (pure shear, uniaxial tension, plane strain, equi-biaxial) with Bezier splines, giving a continuous yield normal at those points.[^R0043]
- The Vegter model assumes tension-compression symmetry and is limited to plane stress, so it is useful only for sheet metal applications.[^R0043]

# Related concepts

- [hosford yield function](/plasticity/hosford-yield-function.md)
- [karafillis boyce yield function](/plasticity/karafillis-boyce-yield-function.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 30
