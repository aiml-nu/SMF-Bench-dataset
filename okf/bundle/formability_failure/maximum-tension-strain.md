---
type: Property
title: maximum tension strain
description: Major strain at which major tension in a sheet reaches its maximum and then decreases, signalling onset of instability.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Major strain at which major tension in a sheet reaches its maximum and then decreases, signalling onset of instability.

# Key facts

- The major tension T1 reaches a maximum at epsilon1 star = n/(1+beta) for a strain-hardening law without pre-strain, where n is the strain hardening exponent.[^R0412]
- In uniaxial tension (beta = -1/2) the maximum occurs at epsilon1 star = 2n, while in plane strain (beta = 0) it occurs at epsilon1 star = n, so plane strain reaches instability earlier; for n = 0.22 values are 0.44 and 0.22.[^R0412]
- With pre-strain epsilon0 included in the hardening law, epsilon1 star = n - (sqrt(3)/2)*epsilon0 for plane strain.[^R0412]

# Equations

- $\epsilon_1^*=\frac{n}{1+\beta}$ — major strain at maximum tension; n strain hardening exponent, beta strain ratio[^R0412]
- $\epsilon_1^*=n-\frac{\sqrt{3}}{2}\epsilon_0\quad(\beta=0)$ — maximum tension strain with pre-strain epsilon0[^R0412]

# Related concepts

- [strain ratio](/plasticity/strain-ratio.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [instability](/formability_failure/instability.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 98, 99, 107
