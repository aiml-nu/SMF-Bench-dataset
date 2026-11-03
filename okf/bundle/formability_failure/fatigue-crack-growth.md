---
type: Phenomenon
title: fatigue crack growth
description: Fatigue crack growth is the sub-critical extension of a crack under cyclic loading, where residual stresses near the crack tip, especially compressive ones, can retard growth.
tags:
- fatigue
- crack growth
- residual stress
- paris law
- crack closure
- overload
sources:
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fatigue crack growth is the sub-critical extension of a crack under repeated loading, described in the Paris regime by a power law in stress intensity range. Residual stress fields near the crack tip change the growth rate. Compressive residual stress from reverse plastic flow retards growth, while tensile residual stress tends to accelerate it. [^R0304][^R0306][^R0311]

# Key facts

### Damage progression
- Fatigue damage progresses through nucleation of microstructural damage, then propagation of coalesced cracks that may grow stably before fast fracture. [^R0304]

### Growth regimes
- Crack growth rate versus stress intensity range shows three regimes: near threshold, a linear Paris regime, and a high growth regime near fast fracture. [^R0311]

### Residual stress and retardation
- In tension-tension fatigue, compressive residual stresses ahead of the crack tip arise from reverse plastic flow on unloading. [^R0304]
- Compressive residual stresses ahead of a crack retard fatigue crack growth, while tensile residual stresses tend to accelerate it. [^R0306]
- A tensile overload enlarges the compressive plastic zone ahead of the crack and causes transient retardation of crack growth. [^R0304][^R0311]
- Ten overloading cycles on a precracked specimen created an extended compressive residual stress zone ahead of the crack that slowed later crack growth. [^R0306]

### Crack closure
- Compressive residual stress can hold a fatigue crack shut for much of the cycle, reducing the effective stress intensity range and extending life. [^R0311]

### Related practice effects
- Warm pre-stressing exploits this compressive zone effect to increase the fracture toughness of cracked components. [^R0304]
- Deep laser shock peening doubled fatigue life in Ti–6Al–4V aerofoils. [^R0311]

# Equations
- Paris law: $\frac{da}{dN}=C\,(\Delta K)^{m}$, where $a$ is crack length, $N$ is number of cycles, $\Delta K$ is stress intensity range, and $C$ and $m$ are experimentally determined constants. [^R0306]
- Paris law (alternate form): $\frac{da}{dN}=A(\Delta K)^m$, where $A$ and $m$ are constants depending on stress ratio, microstructure and environment. [^R0311]

# Practical guidance
- Compressive residual stress zones, such as those from deep laser shock peening or overloading, can be used to slow crack growth and extend fatigue life. [^R0311][^R0306]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [fracture](/formability_failure/fracture.md)
- [residual stress intensity factor](/hardening_microstructure/residual-stress-intensity-factor.md)
- [fatigue strength](/formability_failure/fatigue-strength.md)
- [stress intensity factor](/formability_failure/stress-intensity-factor.md)

[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 8, 9
[^R0306]: Introduction to Residual Stress (1987), p. 16
[^R0311]: Residual stress and its role in failure (2007), p. 38, 39, 40
