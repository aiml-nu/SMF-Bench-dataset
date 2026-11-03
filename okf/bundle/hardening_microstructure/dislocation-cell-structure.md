---
type: Phenomenon
title: dislocation cell structure
description: Cellular dislocation arrangement in deformed metals with dense hard walls and depleted soft interiors, whose evolution contributes to strain path change effects.
tags:
- dislocation cells
- microstructure
- strain path change
- work hardening
- hall-petch
- plastic deformation
sources:
- id: R0287
  resource: /references/R0287.md
  title: Strain path dependency in metal plasticity
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dislocation cell structure is a cellular dislocation arrangement that forms during plastic deformation of metals, consisting of cell walls with high dislocation density and cell interiors with low dislocation density. Its evolution is considered a physical origin of strain path change effects. For modelling, the material with embedded cells is treated as a composite of a periodic array of hard cell walls and soft cell interiors.[^R0302][^R0287]

# Key facts

### Formation and evolution
- Dislocation cells appear after about 3 % strain and are fully developed after about 10 % strain in copper and other metals.[^R0302]
- With increasing deformation the cell size decreases at a decreasing rate, and the walls collapse into cell block boundaries.[^R0302]
- Cell size stops decreasing at strains above 1.[^R0302]

### Relation to flow stress
- A Hall-Petch type relation links flow stress to cell size.[^R0302]
- A decreasing cell size is not necessarily the cause of higher flow stress; experiments suggest that dislocation density, not structure, dictates flow stress.[^R0302]

### Role in strain path change
- Strain path change effects physically originate from the evolution of the microstructure, and the dislocation cell structure evolution contributes to them.[^R0287]

# Equations
- $\sigma_f = C G b / \sqrt{r}$, where $\sigma_f$ is the flow stress, $r$ is the cell size, $C$ is a material constant, $G$ is the shear modulus and $b$ is the Burgers vector. This is a phenomenological Hall-Petch type relation; flow stress increases with decreasing cell size.[^R0302]

# Practical guidance
- Treat the deformed material as a composite of hard cell walls and soft cell interiors when modelling strain path change effects.[^R0287]

# Related concepts

- [strain path change](/hardening_microstructure/strain-path-change.md)
- [slip anisotropy](/hardening_microstructure/slip-anisotropy.md)
- [microbands](/hardening_microstructure/microbands.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0287]: Strain path dependency in metal plasticity (2002), p. 2
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 30, 31, 32
