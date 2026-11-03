---
type: Process
title: tempering
description: Heat treatment of quenched martensite at moderate temperature that relieves stress, reduces hardness and dislocation density, and improves toughness through carbide precipitation and coarsening.
tags:
- tempering
- martensite
- carbides
- heat treatment
- spring steel
- softening
sources:
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0349
  resource: /references/R0349.md
  title: Study of Bauschinger Effect in Various Spring Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tempering is a post-quench heat treatment in which martensite is reheated to a moderate temperature, below the eutectoid temperature, to relieve internal stress and reduce brittleness. It softens the martensite and sets the final hardness, with the softening driven by carbide precipitation, carbide replacement and coarsening, and dislocation loss. Reheating martensite above Ms is also reported to reduce strength and dislocation density, and in medium Mn steels to lower the work hardening rate and restore discontinuous yielding.

# Key facts

### Purpose and hardness
- Tempering reduces brittleness and internal stress of quenched martensite and sets the final hardness of spring steel [^R0349]
- Tempering produces a general softening trend with increasing temperature for all three spring steels, and the rate of softening depends on temperature range and alloy content [^R0349]
- Hardness decreases with increasing tempering temperature; the decline is slow from 250 to about 350 C and faster above about 400 C [^R0349]
- Tempering above 450 C causes cementite to coarsen and spheroidize with recrystallization of ferrite, further softening the steel [^R0349]

### Microstructural changes
- As tempering temperature rises, dislocation density decreases and carbon is rejected further from martensite, reducing tetragonality [^R0349]
- Tempering at 450 C for 300 s after double soaking reduces dislocation density and precipitates carbides in the martensite [^R0137]

### Tempering stages
- Tempering occurs in overlapping stages: epsilon carbide precipitation from 100 to 250 C, austenite decomposition 200 to 300 C, carbide replacement 200 to 350 C, and cementite coarsening above 350 C [^R0349]
- Stage one at about 250 C precipitates epsilon carbide and partly removes tetragonality of martensite; stages two and three near 350 C replace epsilon carbide with cementite and decompose retained austenite [^R0349]
- Martensite embrittlement is greatest when tempering at about 350 C, associated with epsilon carbide dissolution and cementite films on martensite plate boundaries [^R0349]

### Effects on mechanical properties
- Tempering reduced the UTS and work hardening rate of the double soaked steel compared with the as-quenched condition [^R0137]

### Disagreements in source notes
- One note describes tempering as occurring below the eutectoid temperature, while another describes reheating above Ms; both are kept as reported [^R0349][^R0137]

# Equations
- $D = a^2 p \nu e^{-\Delta G_m/RT}$ gives the interstitial diffusion coefficient $D$ of carbon [^R0349], where $a$ is a geometric factor, $a$ (lattice parameter) is the lattice parameter, $p$ is the number of nearest interstitial sites, $\nu$ is the vibration frequency, $\Delta G_m$ is the free energy per mole for a jump, $R$ is the gas constant and $T$ is absolute temperature; $D$ increases with temperature [^R0349]

# Practical guidance
- Spring steel bars were austenitized at 905 C for 12 min, oil quenched, and tempered for 1 hour between 250 C and 550 C to reach target hardness levels [^R0349]
- Avoid tempering near 350 C where embrittlement is greatest, according to the notes on martensite embrittlement [^R0349]

# Related concepts

- [martensite](/hardening_microstructure/martensite.md)
- [hardness](/testing_characterisation/hardness.md)
- [athermal martensite](/hardening_microstructure/athermal-martensite.md)
- [discontinuous yielding](/plasticity/discontinuous-yielding.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [silicon](/hardening_microstructure/silicon.md)
- [carbide precipitation during tempering](/hardening_microstructure/carbide-precipitation-during-tempering.md)
- [hardness effect on bauschinger effect](/hardening_microstructure/hardness-effect-on-bauschinger-effect.md)
- [carbide morphology](/hardening_microstructure/carbide-morphology.md)
- [silicon effect on tempering](/hardening_microstructure/silicon-effect-on-tempering.md)

[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 5, 9
[^R0349]: Study of Bauschinger Effect in Various Spring Steels (1998), p. 35, 36, 37, 48, 55, 56, 60, 62, 63, 74, 85, 86, 93
