---
type: Property
title: dome apex thickness
description: Sheet thickness at the top of the bulged dome, where strain is evaluated; calculated from dome height since it cannot be sensed online.
tags: []
sources:
- id: R0501
  resource: /references/R0501.md
  title: An experimental study on the comparative assessment of hydraulic bulge test analysis methods
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet thickness at the top of the bulged dome, where strain is evaluated; calculated from dome height since it cannot be sensed online.

# Key facts

- Kruglov's thickness approach gave the best agreement with stepwise and optical thickness measurements, while Hill and Chakrabarty-Alexander deviated strongly.[^R0501]
- Apex thickness is related to strain by a logarithmic thickness strain, so thinning at the apex defines the equivalent strain.[^R0501]

# Equations

- $\varepsilon = \varepsilon_{zz} = \ln\left(\frac{t_0}{t}\right)$ — thickness strain: t0 initial thickness, t apex thickness, plastic volume constancy assumed[^R0501]
- $t = t_0\left[\frac{r_c/\rho}{\sin^{-1}(r_c/\rho)}\right]^2$ — Kruglov apex thickness: t apex thickness, t0 initial thickness, r_c die radius, rho bulge radius[^R0501]

# Related concepts

- [kruglov method](/testing_characterisation/kruglov-method.md)
- [bulge radius](/testing_characterisation/bulge-radius.md)
- [flow curve](/hardening_microstructure/flow-curve.md)

[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 2, 3, 8
