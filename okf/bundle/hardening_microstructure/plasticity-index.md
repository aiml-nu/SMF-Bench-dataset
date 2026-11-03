---
type: Property
title: plasticity index
description: Greenwood-Williamson dimensionless parameter indicating whether asperity contacts deform elastically or plastically.
tags:
- plasticity index
- asperity contact
- friction
- surface roughness
- greenwood-williamson
- contact mechanics
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plasticity index is a nondimensional contact parameter proposed by Greenwood and Williamson to decide whether asperities behave elastically or plastically. It combines a material part (E/H) with a geometric part (sigma/rho) built from Young's modulus, hardness, asperity height standard deviation and asperity tip radius. It is used together with asperity theory, and low values produce the strongest decrease of friction coefficient with load.

# Key facts

### Definition and onset of plasticity
- The index combines a material part (E/H) and a geometric part (sigma/rho) built from Young's modulus, hardness, asperity height standard deviation and asperity tip radius [^R0022]
- A plasticity index of about 1 marks the onset of plastic flow, at which only about 2% of asperities have deformed enough to go plastic [^R0022]

### Typical values
- Ball bearing asperities have a plasticity index of about 1/50 and behave elastically [^R0022]
- Loaded turned surfaces have an index of about 20 and behave plastically [^R0022]

### Dependence on load and friction
- The plasticity index is independent of the applied load [^R0022]
- The static friction coefficient versus normal load was plotted for different plasticity index values; the decrease with load is strongest for low plasticity index [^R0028]

### Effect of wear and surface smoothing
- Smoothing the surface (lower standard deviation, larger radius) can decrease the plasticity index with wear; limiting wear debris path length helps achieve this [^R0022]

# Equations
- $\psi = \frac{E}{H}\frac{\sigma}{\rho}$ is the plasticity index, where $E$ is Young's modulus, $H$ is hardness, $\sigma$ is the standard deviation of the asperity height distribution, and $\rho$ is the radius of curvature of the highest asperities [^R0022]

# Practical guidance
- Smoothing the surface (lower standard deviation, larger radius) can decrease the plasticity index with wear; limiting wear debris path length helps achieve this [^R0022]

# Related concepts

- [asperity](/tribology/asperity.md)
- [wear](/tribology/wear.md)
- [yield](/economics_sustainability/yield.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [greenwood and williamson theory](/tribology/greenwood-and-williamson-theory.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 52, 53
[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 6
