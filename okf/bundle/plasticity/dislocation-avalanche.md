---
type: Phenomenon
title: dislocation avalanche
description: Dislocation avalanches are correlated, collective dislocation rearrangements that produce discrete, intermittent strain bursts whose size statistics characterise plasticity in micro-scale crystals.
tags:
- dislocations
- avalanches
- intermittent plasticity
- size statistics
- micro-compression
- slip bursts
sources:
- id: R0010
  resource: /references/R0010.md
  title: Intermittent microplasticity in the presence of a complex microstructure
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A dislocation avalanche is a discrete event in which a number of correlated dislocations swiftly rearrange until they reach a new equilibrium configuration, producing a strain burst [^R0011]. These events arise from long-range interactions between dislocations and appear as intermittent slip bursts in deforming crystals [^R0011][^R0010]. Their size statistics characterise intermittent plasticity and cannot be captured by average quantities alone [^R0011].

# Key facts

### Size statistics
- Avalanche size distributions are scale-free, so average quantities alone do not describe them [^R0011].
- Long-range elastic coupling between dislocations, far beyond the lattice parameter, controls the statistics and gives slip sizes following fractal behaviour up to about the micrometre scale [^R0011].
- In microcrystals the size distribution is often fitted with a truncated power law, where the exponential tail sets a truncation length scale [^R0011].
- Size statistics may follow perfect power laws, truncated power laws, or exponential distributions depending on microstructure [^R0010].
- In pure Al microcrystals the distribution is a truncated power law, while in Al-Cu with un-shearable theta-prime/theta precipitates it is best described by an exponential distribution [^R0010].

### Magnitudes and detection
- In a high-entropy alloy microcrystal, 817 events were extracted with magnitudes from about 0.2 nm (displacement resolution limit) up to 2551 nm; the largest 10% of events cover sizes up to about 100 nm [^R0011].
- Intermittent events are detected as moments where the measured displacement rate is significantly larger than the nominal imposed rate [^R0011].
- Previous work hypothesised that the apparent lack of bulk-scale intermittency may result from tests at strain rates corresponding to absolute displacements larger than individual dislocation events, so the events become indistinguishable [^R0011].
- Discrete plastic events still account for roughly 10-20% of the imposed displacement in the theta-prime/theta microstructure [^R0010].

### Slip line type and velocity profile
- Abrupt strain increments in micro-compression flow curves are caused by avalanches dominated by single-armed dislocation sources, which leave visible slip offsets on the surface [^R0011].
- Creation of new slip lines produces avalanches with singular, sharp velocity profiles with a clearly defined start and finish, whereas reactivation of existing slip lines shows more sluggish behaviour [^R0011].
- Larger avalanches tend to create new slip lines on the surface, while reactivation of existing slip lines is more often due to smaller collective motions [^R0011].

# Equations
No equations are given in the source notes.

# Practical guidance
- Tests at strain rates corresponding to absolute displacements larger than individual dislocation events may hide intermittency, so the events become indistinguishable [^R0011].

# Related concepts

- [slip line](/plasticity/slip-line.md)
- [power-law scaling](/plasticity/power-law-scaling.md)
- [intermittent plasticity](/plasticity/intermittent-plasticity.md)
- [intermittent microplasticity](/plasticity/intermittent-microplasticity.md)
- [precipitate shearability](/hardening_microstructure/precipitate-shearability.md)
- [complementary cumulative distribution function](/testing_characterisation/complementary-cumulative-distribution-function.md)
- [truncated power law](/hardening_microstructure/truncated-power-law.md)
- [peak velocity](/hardening_microstructure/peak-velocity.md)
- [screw dislocation](/hardening_microstructure/screw-dislocation.md)
- [displacement rate](/rate_temperature/displacement-rate.md)
- [jamming-unjamming model](/plasticity/jamming-unjamming-model.md)
- [slip line localization](/plasticity/slip-line-localization.md)

[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 3, 16, 20
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 2, 13, 32, 35, 47, 54, 60, 62, 76, 94, 105
