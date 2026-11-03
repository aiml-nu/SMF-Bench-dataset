---
type: Phenomenon
title: slip line
description: Slip lines are surface step traces left by dislocation slip on crystal surfaces, and in limit-state analysis they are thin concentrated deformation bands that define the failure mechanism.
tags:
- slip line
- dislocations
- avalanche
- slip band
- limit state
- strain localization
aliases:
- slip-line
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Slip lines are surface steps or offsets formed when a group of dislocations exits a crystal surface along a slip plane. They cluster into slip bands because nearby slip planes share favourable stress [^R0011]. In limit-state analysis, the same term refers to thin bands in which deformation concentrates, forming the failure mechanism that finite element meshes must capture [^R0051].

# Key facts

### Surface traces and avalanche signatures
- Slip lines are surface offsets formed by the combined motion of dislocations exiting on a slip plane, and they cluster into slip bands because nearby slip planes share favourable stress [^R0011].
- The slip morphology of a high-entropy alloy microcrystal was indistinguishable from pure FCC single crystals in SEM images [^R0011].
- Avalanches that form new slip lines reach peak velocities up to one order of magnitude higher than avalanches that only reactivate existing slip planes [^R0011].
- Events forming new slip lines show sharp velocity profiles with one short acceleration-deceleration cycle, whereas reactivation events are slower, more irregular and extended in time [^R0011].
- About 50% of new-slip-line events consist of one or two resolvable subpeaks, while about 50% of reactivation events consist of 1 to 5 subevents, with only 10% showing a single isolated profile [^R0011].
- Events that form new slip lines are statistically larger and faster, whereas events reactivating existing slip lines are smaller [^R0011].
- Events creating exactly one new slip line occur about half as often as events reactivating one existing slip line (191 versus 86 events among 817 total, with reactivation the most common category) [^R0011].
- Events spanning many slip lines at once are always a mixture of reactivation and new slip-line formation and set the truncation length scale of the event-size distribution [^R0011].

### Limit-state and finite element context
- Under limit-state conditions deformation tends to concentrate on thin failure bands known as slip-lines, which makes finite element analysis difficult unless the mesh is adapted [^R0051].
- In an equivalent strain-rate plot of a slotted block, V-shaped bands near 45 degrees appear, and their centre line marks the most likely slip-line location [^R0051].
- The collapse mechanism is described as lines of high strain-rate gradient along which plastic slip concentrates [^R0051].

# Practical guidance
- Adapt or refine the finite element mesh where slip lines form, because coarse meshes fail to capture these thin concentrated bands [^R0051].
- For a slotted block, take the centre line of the V-shaped equivalent strain-rate bands as the most likely slip-line location [^R0051].

# Related concepts

- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [peak velocity](/hardening_microstructure/peak-velocity.md)
- [power-law scaling](/plasticity/power-law-scaling.md)
- [slip band](/plasticity/slip-band.md)
- [adaptive mesh refinement](/process_design_simulation/adaptive-mesh-refinement.md)
- [limit analysis](/plasticity/limit-analysis.md)
- [plastic dissipation](/plasticity/plastic-dissipation.md)
- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 11, 45, 49, 54, 58, 59, 60, 61
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 6, 179
