---
type: Property
title: wear rate
description: Wear rate is the volume of material lost per unit sliding distance from a contacting surface, governed by load relative to material hardness and the contact regime.
tags:
- wear
- tribology
- contact mechanics
- hardness
- sliding
- tool wear
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wear rate is the rate at which material is lost from a contacting surface, expressed as volume lost per unit sliding distance. It depends on the load relative to the hardness of the softer material and on the contact regime. It can be computed along the interface and compared across indenter profiles and wear coefficients.

# Key facts

### Sliding contact regime
- For lightly loaded sliders the wear rate stays low and constant while the ratio of load to apparent area is below H/3, where H is the hardness of the softer material [^R0022]
- When the load-to-apparent-area ratio reaches H/3 the wear rate rises abruptly [^R0022]

### Cutting tools
- In cutting tools the wear rate is high for a freshly sharpened tool under gross plastic flow [^R0022]
- Wear rate is low during mid-life of the tool [^R0022]
- Wear rate rises rapidly near the end of tool life when the workpiece softens due to temperature [^R0022]

### Modelling
- The framework predicts contact tractions, wear rates and material removal along the interface for complex loading histories [^R0024]
- Wear rates were compared for rough profiles obtained with different amplitude parameter g0 and number of harmonics nw [^R0024]

# Equations
- Load-to-apparent-area threshold for abrupt wear onset: $p/A \geq H/3$, where $p$ is the load, $A$ is the apparent contact area and $H$ is the hardness of the softer material [^R0022]
- Wear rate is the volume of material lost per unit sliding distance (no explicit formula given in the notes)

# Practical guidance
- Keep the load-to-apparent-area ratio below H/3 to maintain low, constant wear rate for sliders [^R0022]

# Related concepts

- [archard wear equation](/tribology/archard-wear-equation.md)
- [lightly loaded slider](/tribology/lightly-loaded-slider.md)
- [gross plastic deformation](/tribology/gross-plastic-deformation.md)
- [archard wear law](/tribology/archard-wear-law.md)
- [material removal](/tribology/material-removal.md)
- [weierstrass mandelbrot roughness](/tribology/weierstrass-mandelbrot-roughness.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 37, 38, 44, 45
[^R0024]: A variational method to wear with embedded roughness (2025), p. 18
