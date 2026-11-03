---
type: Property
title: forming limit strain
description: Maximum strain a sheet can sustain before strain localisation and fracture, governed by the rate of strain concentration after instability.
tags: []
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Maximum strain a sheet can sustain before strain localisation and fracture, governed by the rate of strain concentration after instability.

# Key facts

- The limit strain depends mostly on the rate of strain localisation that occurs in the unstable stage, and is influenced by stress ratio, strain hardening, strain rate sensitivity, temperature sensitivity, inhomogeneity, friction and surface pressure.[^R0456]
- Sheet instability (onset of localised necking) by Hill's criterion occurs when the sum of principal strains equals the strain-hardening index n, defined as n = (strain) times (d sigma / d epsilon) divided by sigma; in plane strain it occurs where n falls to zero.[^R0456]
- Initial sheet inhomogeneity (variation in thickness times yield stress) causes strain to concentrate early in the weakest area, accelerating localisation.[^R0456]

# Equations

- $\varepsilon_1+\varepsilon_2=n$ — Hill-type instability condition for proportional straining: sum of principal strains equals the strain-hardening index n (n = d sigma/d epsilon times epsilon/sigma).[^R0456]
- $\sigma=\sigma_p\cdot K$ — Effective yield stress as product of strain-hardening function sigma_p (hardening with strain, strain path and temperature) and softening coefficient K (void growth and coalescence, from 1 to 0).[^R0456]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 217, 218, 223, 224
