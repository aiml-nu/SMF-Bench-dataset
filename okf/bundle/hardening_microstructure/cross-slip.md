---
type: Phenomenon
title: cross slip
description: Cross slip is the thermally activated movement of screw dislocations onto intersecting or different glide planes sharing a Burgers vector, a key recovery and annihilation mechanism.
tags:
- dislocations
- cross slip
- recovery
- stacking fault energy
- annihilation
- bcc
aliases:
- cross-slip
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cross slip is the movement of screw dislocations from one glide plane onto another, intersecting or different glide plane that shares the same Burgers vector. It is a thermally activated process that transfers screw dislocations between slip planes so that they can annihilate. Its effectiveness depends on stacking fault energy, effective stress and temperature.

# Key facts

### Rate and conditions
- Cross-slip probability is thermally activated, proportional to exp(-Qcs/kT) and a sinh term in the effective stress, so screw annihilation increases with stress and temperature. [^R0003]
- The cross-slip energy barrier depends on stacking fault energy and effective stress. [^R0003]

### Role in recovery and annihilation
- Cross slip is stated to be the primary mechanism of dislocation annihilation in BCC materials in this model. [^R0003]
- Cross slip has lower activation energy than climb and is thermally more favourable as a rate-controlling recovery mechanism, but measured recovery activation energies (1.7 to 2.9 eV) are well above cross slip in Al (about 1.2 eV). [^R0110]

### Effect of alloying and stacking fault energy
- Mg in Al lowers stacking fault energy, making cross slip less likely. [^R0110]
- Cross slip is difficult in cobalt based alloys because of their low stacking fault energy, which contributes to their high strain hardening rates. [^R0371]
- Cross slip helps increase formability in cold deformation of aluminium alloys because of their very high stacking fault energy. [^R0371]

# Equations
- $P_{cs} \propto \exp(-Q_{cs}/kT)\,\sinh(\tau_{eff}/\dots)$: cross-slip probability, where $Q_{cs}$ is the cross-slip activation energy, $k$ is the Boltzmann constant, $T$ is absolute temperature and $\tau_{eff}$ is the effective stress. The exact sinh argument is not given in the notes. [^R0003]

# Practical guidance
- Alloying with elements that lower stacking fault energy (for example Mg in Al, or the low stacking fault energy of cobalt based alloys) makes cross slip harder, which raises strain hardening. [^R0110][^R0371]

# Related concepts

- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [slip system hardening](/hardening_microstructure/slip-system-hardening.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [dislocation climb](/hardening_microstructure/dislocation-climb.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [activation energy](/hardening_microstructure/activation-energy.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [formability](/formability_failure/formability.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 46, 47, 178
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 109
[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 9, 10
