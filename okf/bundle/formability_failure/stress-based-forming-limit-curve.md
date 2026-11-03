---
type: Model
title: stress-based forming limit curve
description: Forming limit expressed in principal stress space; claimed to be path independent and to depend only on the current stress state, so it can separate safe and necking conditions.
tags: []
sources:
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Forming limit expressed in principal stress space; claimed to be path independent and to depend only on the current stress state, so it can separate safe and necking conditions.

# Key facts

- Experimental stress FLCs for 2008 T4 aluminium obtained from linear and bilinear (prestrained to 0.07 equal biaxial) strain paths coincide within experimental uncertainty, indicating the stress-based FLC is independent of loading history.[^R0303]
- Stress conditions at necking appear to be the causal factor for necking initiation, so keeping the stress state below a single stress FLC keeps forming safe from necking.[^R0303]
- The stress-based FLC is hard to read visually because larger strain changes occur near the necking stress limit, so a magnifying overlay of equivalent strain contours is needed to judge margin of safety.[^R0303]
- Finite element stresses are process-dependent, so the stress state must be monitored at each computation step and compared with the stress FLC.[^R0303]

# Equations

- $\sigma_2^{FLC}=a\,\sigma_1^{FLC}$ — Minor principal stress equals the stress ratio a times the major principal stress; a lies in [-1, +1].[^R0303]
- $\beta=\dot{\varepsilon}_2^{FLC}/\dot{\varepsilon}_1^{FLC}$ — Ratio of plastic principal in-plane strain rates; beta in [-1, +1] defines the strain path direction.[^R0303]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain path](/formability_failure/strain-path.md)
- [effective plastic strain](/hardening_microstructure/effective-plastic-strain.md)
- [yield function](/plasticity/yield-function.md)
- [necking](/formability_failure/necking.md)

[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 3, 4, 6, 8
