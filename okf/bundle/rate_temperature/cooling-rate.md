---
type: Property
title: cooling rate
description: Cooling rate is the rate of heat removal from a steel blank, which in press hardening and post-rolling treatments controls the resulting microstructure, precipitation and mechanical properties.
tags:
- cooling rate
- martensite
- hot stamping
- bainite
- precipitation
- microalloyed steel
aliases:
- quench rate
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cooling rate is the rate at which heat is removed from a blank, either in the die during hot stamping or after rolling and coiling. In hot stamped boron steel it selects whether martensite forms and the resulting strength and hardness. In microalloyed steels it controls precipitate size, distribution and final mechanical properties.

# Key facts

### Martensite formation in hot stamping
- A cooling rate of at least 27 K/s is needed for a full martensitic microstructure of 22MnB5 [^R0431]
- A cooling rate below about 27 K/s can avoid a fully martensitic microstructure in defined areas [^R0431]
- Lower cooling rates lead to softer microstructures, and boron slows this conversion [^R0431]
- Heat transfer to the die falls when die temperature rises, lowering the quench rate [^R0431]

### Tests on Usibor 1500P
- Three cooling rates produced fully martensitic structures, while a fourth produced a mixture of bainite and martensite [^R0436]
- Martensite mechanical properties did not vary with cooling rate, whereas the mixed bainite-martensite microstructure showed reduced yield and ultimate tensile strength [^R0436]
- Cooling rates down to about 14 °C/s produced a fully bainitic structure [^R0436]

### Post-rolling cooling in microalloyed steels
- Cooling rate after rolling and coiling temperature (auto tempering) strongly affect precipitation and mechanical properties of Nb, V, Ti steels [^R0373]
- In Ti-Mo medium carbon steel, direct quenching at 40 C/s, forced air at 1 C/s and furnace cooling at 0.1 C/s were compared; precipitation of Ti and Mo carbides changes with cooling rate [^R0373]
- Shape and size control of the carbides is a key challenge in this steel [^R0373]

# Equations
- Minimum cooling rate for full martensite in 22MnB5: $\dot{T} \geq 27\ \text{K/s}$, where $\dot{T}$ is the cooling rate [^R0431]

# Practical guidance
- Keep the cooling rate at or above about 27 K/s to obtain a fully martensitic microstructure in 22MnB5 [^R0431]
- Control die temperature, since rising die temperature reduces heat transfer and lowers the quench rate [^R0431]

# Related concepts

- [martensitic transformation](/hardening_microstructure/martensitic-transformation.md)
- [heat transfer coefficient](/rate_temperature/heat-transfer-coefficient.md)
- [martensite](/hardening_microstructure/martensite.md)
- [precipitation strengthening](/hardening_microstructure/precipitation-strengthening.md)
- [microalloying elements](/hardening_microstructure/microalloying-elements.md)
- [tool tempering](/hardening_microstructure/tool-tempering.md)
- [post-forming properties](/hardening_microstructure/post-forming-properties.md)
- [bainite](/hardening_microstructure/bainite.md)
- [phase transformation kinetics](/hardening_microstructure/phase-transformation-kinetics.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 59, 61, 64, 65
[^R0431]: A review on hot stamping (2010), p. 2, 4, 5, 14
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 11
