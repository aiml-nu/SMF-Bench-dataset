---
type: Property
title: surface topography
description: Roughness and asperity geometry of tool and blank surfaces, which governs real contact area, friction and forming force in micro forming.
tags:
- surface topography
- roughness
- asperity
- friction
- micro forming
- contact area
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface topography describes the roughness and asperity geometry of tool and blank surfaces. It controls the real contact area between them, which in turn governs friction, forming force and surface quality. Its influence is strongest in micro forming, where the global forming force is more sensitive to surface properties than in macro forming [^R0406].

# Key facts

### Friction mechanisms
- Dry contact friction arises from adhesion, deformation of asperities, plowing by wear particles and hard asperities, and a ratchet mechanism of asperities climbing over each other [^R0406].
- Surface topography has more influence on the coefficient of friction (COF) at low contact pressures than at high ones [^R0475].
- Rougher tool surfaces give higher COF in multi-scale contact models [^R0475].

### Tool and blank roughness interaction
- Tool asperities sharper than blank asperities plastically deform the blank asperities at high contact pressure, increasing adhesion, plowing and friction [^R0406].
- With a smooth tool, a rougher blank gave a lower punch force than a smooth blank because its real contact area is smaller [^R0406].
- With a rough tool, blank roughness had little effect on forming force, showing that tool roughness dominates friction [^R0406].

### Forming force
- A rougher tool gave higher punch forces than a smooth tool in simulation, with the largest difference in ironing force [^R0406].

### Example surfaces
- EN AW-5182 and EN AW-6016-T4 sheets had electrical discharge textured surfaces with Ra of 0.9 µm and 0.8 µm respectively [^R0475].

# Practical guidance
- Because the global forming force in micro forming is more sensitive to surface properties, surface design of tools and blanks becomes more important [^R0406].

# Related concepts

- [friction size effect](/tribology/friction-size-effect.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [ironing](/plasticity/wall-ironing.md)
- [asperity flattening](/tribology/asperity-flattening.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [multi-factor friction model](/process_design_simulation/multi-factor-friction-model.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 125, 142, 143, 144
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 2, 3
