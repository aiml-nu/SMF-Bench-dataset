---
type: Test Method
title: EBSD
description: Electron backscatter diffraction (EBSD) is a surface technique used to measure grain orientations, phases, grain structure and texture, and to link them to mechanical behaviour.
tags:
- ebsd
- grain orientation
- texture
- misorientation
- microstructure
- mtex
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Electron backscatter diffraction (EBSD) is a technique that measures grain orientations and phases on a polished surface. It maps grain structure, texture and misorientation. In the studied work it is used to relate yield surface evolution after deformation to microstructural changes.

# Key facts

### Grain reconstruction and data processing
- Grains are reconstructed from EBSD data by joining neighbouring pixels whose misorientation is below a threshold of 0.05 degrees, and grains smaller than 0.01 micrometres are removed [^R0003]
- Indexed and non-indexed points are separated, and non-indexed zones are filled before generating orientation maps [^R0003]
- The thesis processes EBSD data in MTEX [^R0003]

### Application to yield surface evolution
- EBSD inverse pole figure maps and pole figures were used to link yield surface evolution to grain size, recrystallization and texture changes in the Ti-Cu bimetal [^R0100]
- Higher shear strain amplitude in combined loading activated more slip systems and produced more recrystallization and grain refinement at the interface, which mainly drove the softening observed in the bimetal [^R0100]

# Practical guidance
- Reconstruct grains by joining neighbouring pixels with misorientation below 0.05 degrees, and remove grains smaller than 0.01 micrometres [^R0003]
- Separate indexed and non-indexed points and fill non-indexed zones before generating orientation maps [^R0003]

# Related concepts

- [crystal orientation](/testing_characterisation/crystal-orientation.md)
- [texture](/hardening_microstructure/texture.md)
- [pole figure](/testing_characterisation/pole-figure.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [slip system](/plasticity/slip-system.md)
- [twinning](/hardening_microstructure/twinning.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 224, 225
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 166, 167, 169, 171
