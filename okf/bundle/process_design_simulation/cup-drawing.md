---
type: Process
title: cup drawing
description: Deep drawing of a circular blank into a cylindrical cup by a punch through a die, used to study earing, anisotropy and constitutive model predictions.
tags:
- cup drawing
- deep drawing
- earing
- anisotropy
- blank holder
- benchmark
aliases:
- circular cup drawing
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cup drawing is a deep drawing process in which a circular blank is formed into a cylindrical cup by a punch pressed through a die, with a blank holder controlling the flange. It is used as a benchmark for anisotropic constitutive models, via cup height profile and ears, and for wrinkling and earing studies. The test combines material response with friction, holder force and sheet bending effects.[^R0131][^R0500][^R0385]

# Key facts

### Stress state
- In cup drawing the flange is in radial tension and tangential compression, while the cup wall is in radial and tangential tension, and the punch-bottom region is lightly stressed.[^R0131]

### Earing and anisotropy
- Anisotropic yield behaviour produces ears in the drawn cup; a model with strongly anisotropic parameters gave four ears, while the isotropic von Mises material deformed homogeneously around the circumference.[^R0131]
- Normalised cup height differed by about 3 to 4 percent above and below the von Mises reference for the anisotropic parameter sets, so this difference is not negligible when comparing with experiments.[^R0131]

### Test setup
- Test setup used punch diameter 97.46 mm, punch profile radius 12.70 mm, die opening diameter 101.48 mm, die profile radius 12.70 mm, blank radius 158.76 mm and sheet thickness 1.6 mm.[^R0500]
- For AA2090-T3 the test used a punch diameter of 97.46 mm, die opening 101.48 mm, blank 158.76 mm, blank holder force 22.2 kN and friction coefficient 0.1.[^R0048]
- The FE model used one quarter of the cup with 7440 incompatible eight-node solid elements and rigid punch, holder and die.[^R0048]

### Friction and holder force
- In the simulated cup drawing, Coulomb friction coefficients were 0.01 between blank and die, 0.01 between blank and holder and 0.15 between blank and punch.[^R0131]
- The cup drawing test combines the effects of friction, blank holder force and sheet bending-unbending, not only material response.[^R0500]

### Wrinkling benchmark
- The Numisheet 2014 Benchmark 4 is a cup drawing wrinkling benchmark used to validate side-wall wrinkling simulations.[^R0385]

# Equations
- $\tau = \mu \sigma_n$: Coulomb friction, where $\tau$ is the shear friction stress, $\mu$ the friction coefficient and $\sigma_n$ the normal contact stress.[^R0131]

# Practical guidance
- A blank holder force of 22.2 kN, about 1 percent of the yield force, with friction coefficient 0.1 was used to minimize the effect of blank holding and friction while avoiding wrinkling.[^R0500][^R0048]

# Related concepts

- [earing](/quality_defects/earing.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)
- [anisotropy](/plasticity/anisotropy.md)
- [springback](/springback_residual/springback.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [side-wall wrinkling](/quality_defects/wall-wrinkling.md)
- [punch force](/process_design_simulation/punch-force.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 8
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 77, 78, 79, 80, 81
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 10, 12
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 13, 14
