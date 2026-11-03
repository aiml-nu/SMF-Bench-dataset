---
type: Model
title: barlat yld2000-2d yield criterion
description: Anisotropic plane-stress yield function (Yld2000-2D) used in a thermo-mechanical version to model alloy 718 hot forming with temperature-dependent yield surfaces.
tags: []
sources:
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Anisotropic plane-stress yield function (Yld2000-2D) used in a thermo-mechanical version to model alloy 718 hot forming with temperature-dependent yield surfaces.

# Key facts

- The thermo-mechanical Yld2000-2D model was calibrated with uniaxial tensile data in L, D, T directions and biaxial bulge data between 20 and 1000 °C.[^R0451]
- The flow potential exponent was set to 8, as recommended for FCC materials.[^R0451]
- The yield surface shrinks in area with increasing temperature while keeping its shape, except at 1000 °C where it changes shape.[^R0451]
- The Lankford coefficient in the biaxial stress state was assumed equal to one at all temperatures.[^R0451]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [yield stress](/plasticity/yield-stress.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [springback](/springback_residual/springback.md)

[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 4, 6, 9, 10, 11
