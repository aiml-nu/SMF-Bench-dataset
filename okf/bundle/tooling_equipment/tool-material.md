---
type: Material
title: tool material
description: Tool steel choice and heat treatment for sheet metal forming and fine-blanking tooling, governing galling resistance, toughness and local heat transfer.
tags:
- tool steel
- galling
- heat treatment
- tempering
- thermal conductivity
- fine blanking
sources:
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
- id: R0480
  resource: /references/R0480.md
  title: 'Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tool steels used in sheet metal forming are selected for resistance to plastic deformation, wear and galling, and for toughness. Mostly high-speed and cold-work steels are used for fine-blanking tooling, and their heat treatment strongly affects performance. Tool steels with different thermal conductivities can also be combined in a modular tool system to control local heat transfer.

# Key facts

### Galling resistance
- Nitrogen-alloyed powder metallurgy cold work tool steel (Grade C, 63 HRC) gave the best galling performance, delaying the transition to severe adhesive wear beyond 300 m at 100 and 200 N [^R0465]
- Conventional AISI D2 tool steel with large elongated carbides performed worst, reaching the second friction regime earlier than the PM steels [^R0465]
- Small, round, homogeneously distributed carbides and nitrides in PM steels reduce adhesion to the transferred sheet compared with D2 [^R0465]
- Increasing tool hardness from 59 to 63 HRC in the PM steel lengthened the sliding distance before the first friction transition [^R0465]

### Materials and hardness
- Punch and die commonly use high-speed steels such as W18Cr4V, W6Mo5Cr4V2 and Cr12MoV, hardened to about 60 to 64 HRC [^R0480]

### Heat treatment
- Low-range tempering (about 200 to 315 C) gives the best toughness [^R0480]
- Intermediate range tempering is not recommended because toughness is severely degraded; high-range tempering is acceptable [^R0480]
- Minimum quenching rates for high-alloy cold-work tool steels are often above 20 C per minute to obtain a fully martensitic structure and avoid bainite and pearlite [^R0480]

### Thermal behaviour in modular tooling
- Modular tool sequences made of tool steels with thermal conductivities from 7 to 66 W/mK allow heat transfer to be controlled along the part surface [^R0431]
- Tool sequences with different thermal boundary conditions reach thermal steady state after different numbers of strokes, which affects part properties [^R0431]

# Practical guidance
- Prefer nitrogen-alloyed PM steels with fine carbides and nitrides where galling is a concern [^R0465]
- Use low-range tempering (about 200 to 315 C) for best toughness and avoid the intermediate tempering range [^R0480]
- Keep quenching rates above about 20 C per minute for high-alloy cold-work steels to obtain a fully martensitic structure [^R0480]

# Related concepts

- [tool tempering](/hardening_microstructure/tool-tempering.md)
- [heat transfer coefficient](/rate_temperature/heat-transfer-coefficient.md)
- [galling](/tribology/galling.md)
- [surface polishing](/tooling_equipment/surface-polishing.md)
- [DLC coating](/tribology/diamond-like-carbon-coating.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [tool wear](/tooling_equipment/tool-wear.md)
- [coating for fine-blanking tooling](/tooling_equipment/coating-for-fine-blanking-tooling.md)

[^R0431]: A review on hot stamping (2010), p. 14
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 1, 2, 6, 7, 8
[^R0480]: Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 9, 10
