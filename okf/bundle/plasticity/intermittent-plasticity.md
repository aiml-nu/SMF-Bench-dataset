---
type: Phenomenon
title: intermittent plasticity
description: Intermittent plasticity is discontinuous, jerky plastic flow in small crystals, made of discrete dislocation avalanches with power-law size statistics.
tags:
- plasticity
- dislocation avalanches
- small scale
- power law
- strain bursts
- crystal plasticity
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Intermittent plasticity is discontinuous, jerky strain bursts during plastic deformation of small crystals, arising from collective dislocation avalanches rather than homogeneous dislocation motion. It appears at small scales and low strain rates as abrupt strain increments separated by smooth segments. [^R0011]

# Key facts

### Observation and scale
- Early zinc crystal experiments showed abrupt jerky strain increases appearing as sudden jumps on stress-strain curves, contradicting homogeneous continuous flow. [^R0011]
- At micron scales, intermittent slip dominates plastic deformation and produces strain increments on the scale of a Burgers vector. [^R0011]
- At small scales and low strain rates, intermittent plasticity is a dominant plastic mechanism, appearing as abrupt strain increments (dislocation avalanches) separated by smooth stress-strain segments. [^R0011]

### Avalanche statistics
- Intermittent slip sizes follow a power-law distribution and are scale-free, meaning they are not linked to a fixed inherent length scale of the crystal. [^R0011]
- Avalanche size statistics are often described by a truncated power law, whose complementary cumulative distribution has exponent tau = alpha - 1. [^R0011]

### Coexistence with smooth activity
- Intermittent plasticity coexists with smooth Gaussian (uncorrelated) dislocation activity; both operate simultaneously during plastic flow, and predictive plasticity models must account for both. [^R0011]

# Equations
- Truncated power-law probability of avalanche size: $P(S) \propto S^{-\alpha} e^{-\delta S}$, where $S$ is avalanche size, $\alpha$ is the scaling exponent, and $\delta$ is the exponential cutoff parameter. [^R0011]
- Complementary cumulative distribution: $C(S) \propto S^{-\tau} e^{-\mu S}$ with $\tau = \alpha - 1$, where $\tau$ is its exponent and $\mu$ is a non-universal cutoff parameter. [^R0011]

# Practical guidance
- No explicit recommendations are given in the source notes.

# Related concepts

- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [power law distribution](/plasticity/power-law-distribution.md)
- [size effect](/plasticity/size-effect.md)
- [dislocation theory](/plasticity/dislocation-theory.md)
- [event size truncation](/plasticity/event-size-truncation.md)
- [microcompression](/testing_characterisation/microcompression.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 9, 13, 14, 87, 94, 99, 104, 109
