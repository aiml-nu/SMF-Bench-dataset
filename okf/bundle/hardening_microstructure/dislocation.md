---
type: Phenomenon
title: dislocation
description: A line defect in the crystal lattice whose motion (slip) along slip planes carries plastic deformation and drives work hardening in metals.
tags:
- dislocation
- plasticity
- slip
- work hardening
- lattice defect
- metals
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0363
  resource: /references/R0363.md
  title: 'High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction'
- id: R0368
  resource: /references/R0368.md
  title: Concept of Strain Hardening and Effects of Mechanical Working
- id: R0370
  resource: /references/R0370.md
  title: Ductility in Metals
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0378
  resource: /references/R0378.md
  title: Strain Hardening & Strength (Technical Tidbits Issue No. 17)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A dislocation is a line lattice defect in crystalline materials and is the characteristic carrier of plastic deformation. Its motion, also called slip, produces permanent deformation, whereas stretching of atomic bonds is reversible elastic deformation [^R0370]. Dislocations are generally of mixed character, combining edge and screw components [^R0004]. Their tangling and pile-up control strain hardening [^R0376][^R0368].

# Key facts

### Types and geometry
- Dislocations are classified as edge, screw and mixed types [^R0004][^R0403].
- An edge dislocation forms from an extra half plane of atoms; its line moves parallel to the applied shear stress [^R0403].
- A screw dislocation has atoms arranged in a helix; its line moves perpendicular to the applied stress [^R0403].
- Dislocations extend through the material in three dimensions and can be pictured as a meandering line or curve throughout the crystal [^R0370].
- A dislocation has a core of large lattice distortion that diminishes with distance, producing long-range straining of the crystal [^R0004].

### Motion and slip
- Dislocations move along slip planes and along densely packed atomic planes through grains [^R0490][^R0317].
- Slip occurs more easily in metals than in covalent solids such as diamond or ionic solids such as NaCl [^R0370].
- Easy slip requires atoms that are close together along the slip direction but widely separated perpendicular to the slip plane [^R0370].
- All permanent deformation of a metal comes from the movement of dislocations through the grains [^R0378][^R0317].

### Hardening, pile-up and loss of plasticity
- Dislocations stop at boundaries or obstacles; as they are used up during deformation the metal loses plasticity [^R0490].
- Under load, dislocations pile up at grain boundaries and annihilate like and unlike dislocations; the net remaining dislocations then control deformation [^R0368].
- Dislocations become pinned or tangled during deformation, which hardens the material [^R0376].
- Dislocation density increases with larger strain [^R0317].
- Dislocation microstructures developing during different deformation modes contribute to flow curve differences [^R0275].
- After pulsing in regions of high strain concentration, EBSD and TEM studies showed a transition from dislocation tangles to organized subgrain structures [^R0363].
- Metals can also be hardened by blocking slip planes with impurities or alloying elements, creating small grains, or heat treatment [^R0490].

### Stored energy
- Locked-in stored energy resides around statistically stored and geometrically necessary dislocations in a plastically deformed material [^R0104].

### Nano and micro scale
- In nano- and micrometre-scale materials, dislocations are introduced from the surface because pre-existing dislocations are lacking [^R0403].

### Disagreements in sources
- One source states that dislocation tangling and rearrangement control work hardening and stress relief and are the proposed mechanism for electroplastic softening [^R0363] (summary-level statement only; no supporting fact in the notes beyond the summary).

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [peach-koehler force](/plasticity/peach-koehler-force.md)
- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [statistically stored dislocation](/hardening_microstructure/statistically-stored-dislocation.md)
- [plastic work](/hardening_microstructure/plastic-work.md)
- [free energy](/plasticity/free-energy.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [texture](/hardening_microstructure/texture.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 3
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 21
[^R0275]: Strain path dependence of flow curves (1991), p. 5
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 15
[^R0363]: High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction (2025), p. 5
[^R0368]: Concept of Strain Hardening and Effects of Mechanical Working (), p. 3
[^R0370]: Ductility in Metals (2016), p. 1, 2, 3
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 3
[^R0378]: Strain Hardening & Strength (Technical Tidbits Issue No. 17) (2010), p. 1
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 17, 18, 19
[^R0490]: Roll Forming Handbook (2005), p. 171
