---
type: Model
title: paraboloid yield surface
description: The Burzynski-Torre paraboloid case of the Burzynski yield condition, in which the yield function is quadratic in effective stress and linear in hydrostatic stress, with the paraboloid apex governed by the strength differential factor.
tags: []
sources:
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The Burzynski-Torre paraboloid case of the Burzynski yield condition, in which the yield function is quadratic in effective stress and linear in hydrostatic stress, with the paraboloid apex governed by the strength differential factor.

# Key facts

- The paraboloid form arises when the shear yield stress equals the square root of the product of tensile and compressive yield stresses.[^R0049]
- The paraboloid yield function can be written as sigma_e squared plus 3(k-1) times hydrostatic stress times the tensile yield stress minus 2k times the tensile yield stress squared equals zero, with k the ratio of compressive to tensile yield stress.[^R0049]

# Equations

- $\sigma_e^2+3(k-1)\sigma_m\sigma_T^Y-2k(\sigma_T^Y)^2=0$ — Burzynski-Torre paraboloid yield condition; sigma_e effective stress, sigma_m hydrostatic stress, sigma_T^Y tensile yield stress, k compressive-to-tensile yield ratio[^R0049]
- $\sigma_T^Y=\frac{1}{2k}\left[3(k-1)\sigma_m+\sqrt{9(k-1)^2\sigma_m^2+4k\sigma_e^2}\right]$ — Tensile yield stress solved from the paraboloid condition as a function of hydrostatic and effective stress[^R0049]

# Related concepts

- [burzynski yield condition](/plasticity/burzynski-yield-condition.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [return mapping algorithm](/process_design_simulation/return-mapping-algorithm.md)

[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 2
