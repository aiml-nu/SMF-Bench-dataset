---
type: Phenomenon
title: recovery
description: Recovery is the annealing or deformation-assisted softening of a deformed metal by dislocation annihilation and rearrangement without migration of high angle grain boundaries.
tags:
- recovery
- dislocations
- annealing
- softening
- dynamic recovery
- recrystallization precursor
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Recovery is the set of annealing processes in deformed metals that occur without migration of high angle grain boundaries, typically misorientation above 15 degrees[^R0111]. It proceeds through annihilation and rearrangement of dislocations, changing the microstructure fairly homogeneously without strongly affecting grain boundaries[^R0112]. It only partially restores properties, because the dislocation structure reaches a metastable state rather than being fully removed[^R0112]. Recovery consumes stored energy and is a precursor of recrystallization[^R0110][^R0111].

# Key facts

### Mechanisms
- Physical processes in recovery include dislocation annihilation, dislocation rearrangement into subgrains, and subgrain growth[^R0110].
- Recovery is often rate-controlled by thermally activated dislocation glide or cross slip, or by dislocation climb[^R0110].
- Recovery mechanisms are directly related to the deformation microstructure, so recovery shows a strong dependence on grain orientation (texture)[^R0111].

### Kinetics
- During annealing, recovery follows quasi-logarithmic kinetics with an apparent activation energy that increases over time[^R0111].
- The recovery term is proportional to the slip resistance raised to a power and is thermally activated, so more recovery occurs as dislocation accumulation increases[^R0013].
- A power of d = 3 was used as a starting value for intermediate/high stress and temperatures between about 0.4 and 0.7 of the melting temperature[^R0013].

### Dynamic recovery
- Recovery can also occur during plastic deformation as dynamic recovery[^R0111].
- Recovery can occur during deformation at high temperature (dynamic recovery), which plays an important role in creep and hot working[^R0112].
- Dynamic recovery reduces both the energy storage rate and the work hardening rate[^R0111].
- Dynamic recovery occurs much faster than static recovery at the same temperature because of concurrent deformation[^R0111].
- Balancing hardening and recovery is necessary for accurate prediction of strain dwells longer than about 1000 hours[^R0013].

### Significance
- Recovery consumes stored energy and so controls how much driving force remains for subsequent recrystallization[^R0110].
- Dynamic and static recovery can be better controlled so that stronger and thermally more stable metals and alloys can be produced with less energy[^R0111].

# Equations
- Recovery rate: $r=A\,g_\alpha^{d}\exp\left(-\frac{Q}{RT}\right)$, where $r$ is the recovery rate, $A$ is a fitting constant, $g_\alpha$ is the slip resistance, $d$ is the power (see above), $Q$ is the creep activation energy, $R$ is the gas constant, and $T$ is the absolute temperature[^R0013].

# Practical guidance
- Dynamic and static recovery can be better controlled so that stronger and thermally more stable metals and alloys can be produced with less energy[^R0111].

# Related concepts

- [stored energy](/hardening_microstructure/stored-energy.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [slip hardening](/hardening_microstructure/slip-hardening.md)
- [creep](/rate_temperature/creep.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)
- [recovery kinetics](/rate_temperature/recovery-kinetics.md)
- [dislocation climb](/hardening_microstructure/dislocation-climb.md)
- [low energy dislocation structure](/hardening_microstructure/low-energy-dislocation-structure.md)
- [texture](/hardening_microstructure/texture.md)
- [coarsening by triple junction motion](/hardening_microstructure/coarsening-by-triple-junction-motion.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [static recovery](/hardening_microstructure/static-recovery.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 11, 18, 24
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 41, 42, 48
[^R0111]: Deformation Microstructure and Recovery (2020), p. 3, 6, 11, 33
[^R0112]: Introduction (Chapter 1) (2004), p. 2, 3
