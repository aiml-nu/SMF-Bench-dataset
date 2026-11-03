---
type: Model
title: mean field theory
description: Approach that averages out degrees of freedom in many-body systems to reduce them to simpler two-body problems; ABBM pinning-depinning model is an example for dislocations.
tags: []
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

Approach that averages out degrees of freedom in many-body systems to reduce them to simpler two-body problems; ABBM pinning-depinning model is an example for dislocations.

# Key facts

- The ABBM model describes an interface pinning and depinning from particles driven by an external field, giving a pinning-depinning transition applied to intermittent slip.[^R0011]
- Pinning-depinning models predict avalanche velocity profiles of the form v(t) proportional to A t exp(-B t^2) and peak velocity scaling as S^0.5.[^R0011]

# Equations

- $v_{peak} \propto S^{0.5}$ — peak avalanche velocity scales with the square root of event size S[^R0011]
- $v(t) \propto A t e^{-B t^2}$ — avalanche velocity profile over time with fit constants A and B[^R0011]

# Related concepts

- [power law distribution](/plasticity/power-law-distribution.md)
- [jamming-unjamming model](/plasticity/jamming-unjamming-model.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 15, 16, 17
