---
type: Phenomenon
title: reverse plastic strain
description: Reverse plastic strain is the partial recovery of plastic strain during unloading or cyclic loading in nanocrystalline and ultrafine grained metals, driven by reverse motion of dislocation pile-ups at grain boundaries and enhanced by grain size heterogeneity.
tags:
- reverse plastic strain
- early bauschinger effect
- nanocrystalline metals
- grain boundaries
- dislocation pile-up
- grain size distribution
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Reverse plastic strain is the reduction of plastic strain observed during unloading, compared with the expected linear elastic unloading, in nanocrystalline and ultrafine grained metals; it is also called the early Bauschinger effect. It is driven by reverse motion of dislocation pile-ups at grain boundaries and is also described as partial recovery of plastic strain during unloading and cyclic loading. [^R0113]

# Key facts

### Mechanism
- Reverse plastic strain occurs when dislocations pile up against grain boundaries, producing substantial back flow from reverse dislocation motion. [^R0113]
- No reverse deformation is seen when dislocations are absorbed into boundaries. [^R0113]
- In phase field dislocation dynamics simulations, reverse plastic strain appears during unloading, consistent with experiments on nanocrystalline metals. [^R0113]

### Dependence on strain and grain structure
- Simulations indicate reverse plastic strain increases with applied strain and reaches a plateau. [^R0113]
- The plateau is reached as the maximum applied strain increases; in the simulations the plateau was reached at maximum strains above about 12%. [^R0113]
- The plateau value depends on mean grain size and grain size distribution, with more grain size variability giving more reverse strain. [^R0113]
- Reverse plastic strain is largest for inhomogeneous grain structures (volume fraction of large grains 0.5), but uniform grain size structures also show reverse strain because of dislocation pile-ups. [^R0113]
- The microstructure with the largest grain size distribution (large grain volume fraction 0.5) recovered about 40% of plastic strain, while other samples recovered below 15%. [^R0113]

# Equations
No equations are given in the source notes.

# Practical guidance
- Grain size heterogeneity should be considered when estimating the amount of reverse plastic strain, since broader grain size distributions give larger recovery. [^R0113]

# Related concepts

- [dislocation pile-up](/hardening_microstructure/dislocation-pile-up.md)
- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [grain size effect](/hardening_microstructure/grain-size-effect.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [hall-petch effect](/hardening_microstructure/hall-petch-effect.md)
- [residual stress](/springback_residual/residual-stress.md)
- [plastic strain recovery](/hardening_microstructure/plastic-strain-recovery.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 17, 18, 34, 37, 38, 39, 42, 48
