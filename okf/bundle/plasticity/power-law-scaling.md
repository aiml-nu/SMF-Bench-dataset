---
type: Model
title: power-law scaling
description: Power law scaling describes scale-free avalanche size statistics in plastic deformation, often modified by exponential or Weibull cutoffs at large sizes.
tags:
- power law
- avalanche statistics
- scale-free
- truncated distribution
- weibull
- crackling noise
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
Power law scaling describes avalanche event sizes that follow a scale-free distribution, with probability decaying as a power of event size S. In practice, these distributions are often modified by an exponential cutoff or fitted with Weibull forms that set a characteristic size at large S. The scaling exponent tau and the cutoff parameters determine how the statistics depart from a pure power law.

# Key facts

### Pure and precipitate-containing alloys
- Pure Al avalanche statistics are scale-free over a broad range, with scaling exponent tau around 0.5 [^R0010]. This value is reported as close to mean-field depinning but is described as likely coincidental, since literature values lie between 1 and 2 [^R0010].
- Introducing un-shearable precipitates suppresses the power-law tail and shifts statistics to an exponential, scale-dependent form [^R0010][^R0010].

### High-entropy alloy microcrystal
- Event-size distributions for the total set are best described by a truncated power law, with the cutoff linked to avalanches spanning the whole sample [^R0011].
- Subcategories of events are better fitted by Weibull distributions [^R0011].
- Subsets involving only reactivation of existing slip decay faster, while subsets involving newly formed slip planes have shallower decay and larger magnitudes [^R0011].

# Equations
- Exponentially truncated power law for event size S: $P(S) \propto S^{-\tau} e^{-L S^{-1}}$, where $\tau$ is the scaling exponent and $L$ is a material-specific length scale [^R0010].
- Complementary cumulative distribution of event size: $C(S) \propto S^{-\tau} e^{-\mu S}$, where $\tau = \alpha - 1$ and $\mu$ is a non-universal cutoff parameter [^R0010].
- Weibull probability density for event size S: $P(S)\propto k\eta^{k}S^{k-1}e^{-(\eta S)^{k}}$, where $k$ is the shape parameter and $\eta$ is the scale parameter [^R0011].

# Related concepts

- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [complementary cumulative distribution function](/testing_characterisation/complementary-cumulative-distribution-function.md)
- [precipitate shearability](/hardening_microstructure/precipitate-shearability.md)
- [maximum likelihood estimation](/testing_characterisation/maximum-likelihood-estimation.md)
- [slip line](/plasticity/slip-line.md)

[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 2, 3, 16, 18
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 49, 50
