---
type: Property
title: peierls stress
description: Peierls stress is the lattice friction stress a dislocation must overcome to glide, with a thermal dependence in BCC metals.
tags:
- peierls stress
- dislocations
- bcc metals
- lattice friction
- plasticity
- screw dislocation
aliases:
- Peierls stress
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Peierls stress is the lattice friction stress that a dislocation must overcome to glide. In BCC metals it acts as a barrier to screw dislocation motion that depends on temperature. In the phase field dislocation-obstacle model it serves as the initial threshold for plastic slip.

# Key facts

### Thermal and athermal behaviour
- The Peierls stress is a barrier with thermal dependence on activation of dislocation motion in BCC metals [^R0003]
- Decreasing temperature increases lattice friction from the Peierls potential, decreasing the elastic screening distance 2d0 and arresting avalanches sooner [^R0011]
- Local stresses in BCC microcrystals can greatly exceed the Peierls stress near screw dislocation pileups, enabling non-thermal collective screw activity [^R0011]

### Plastic threshold in the phase field dislocation-obstacle model
- The Peierls stress introduces an initial threshold for plastic activity: macroscopic slip stays zero until the back stress on the slip system reaches the Peierls stress during loading [^R0113]
- During unloading, macroscopic slip stays zero until the back stress reaches the negative Peierls stress [^R0113]

# Equations
- Obstacle reaction at zero obstacle index: $h_0^{n+1}=b\tau_p\,\mathrm{sign}(\gamma^{n+1}-\gamma^n)$, where $h_0^{n+1}$ is the obstacle reaction at step $n+1$, $b$ is the Burgers vector, $\tau_p$ is the Peierls stress, and $\gamma$ is the slip, with the sign set by the direction of the slip increment when slip is active [^R0113]

# Practical guidance
- Local stresses near screw dislocation pileups in BCC microcrystals can exceed the Peierls stress, so collective screw activity need not be thermally assisted [^R0011]

# Related concepts

- [bcc metal plasticity](/plasticity/bcc-metal-plasticity.md)
- [screw dislocation](/hardening_microstructure/screw-dislocation.md)
- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [dislocation obstacle interaction](/plasticity/dislocation-obstacle-interaction.md)
- [phase field dislocation dynamics](/plasticity/phase-field-dislocation-dynamics.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 25
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 63, 67, 69, 70
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 148, 149
