---
type: Property
title: bulge radius
description: Radius of curvature of the spherical dome, calculated from dome height and die geometry because it is hard to measure online.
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

Radius of curvature of the spherical dome, calculated from dome height and die geometry because it is hard to measure online.

# Key facts

- Panknin's bulge radius formula gave results closer to manual step-wise measurements and optical measurements than Hill's formula.[^R0501]
- Measured bulge radii in rolling and transverse directions did not differ, supporting the assumption of a spherical dome.[^R0501]
- Hill and Panknin bulge radius formulas gave acceptable results even at dome height above 28 mm in the study.[^R0501]

# Equations

- $\rho = \frac{r_c^2 + h_d^2}{2h_d}$ — Hill bulge radius: rho bulge radius, r_c die cavity radius, h_d dome height[^R0501]
- $\rho = \frac{(r_c+r_f)^2 + h_d^2 - 2r_f h_d}{2h_d}$ — Panknin bulge radius: r_c die cavity radius, r_f upper die fillet radius, h_d dome height, rho bulge radius[^R0501]

# Related concepts

- [dome height](/testing_characterisation/dome-height.md)
- [panknin method](/testing_characterisation/panknin-method.md)
- [hill method](/testing_characterisation/hill-method.md)

[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 3, 5, 7, 8
