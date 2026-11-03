---
type: Phenomenon
title: solid solution strengthening
description: Strengthening of a metal matrix by dissolved solute atoms that create size mismatch and hinder dislocation slip, with strength increasing with solute content.
tags:
- solid solution
- strengthening
- dislocations
- aluminium alloys
- Al-Cu
- Al-Mg
sources:
- id: R0010
  resource: /references/R0010.md
  title: Intermittent microplasticity in the presence of a complex microstructure
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Solid solution strengthening is the increase of strength produced by alloying elements dissolved in the matrix. Solute atoms, either substitutional or interstitial, create a size mismatch with matrix atoms that hinders dislocation slip [^R0373]. The solute stays dissolved and does not precipitate out of the solid solution [^R0373]. In Al-Cu alloys the contribution scales linearly with the dissolved copper weight fraction [^R0010][^R0011].

# Key facts

### Al-Cu
- For Al-4.85 wt% Cu the solid solution contribution is modelled as linear in Cu weight fraction with constant H = 22 MPa and exponent n = 1 [^R0010].
- For Al-Cu binary alloys the same linear model uses H = 22 MPa and n = 1 [^R0011].
- Retained solid solution copper contributes significantly to the strength of Al-Cu alloys with high copper content, and the model predicts the observed AlCuSS strength increase well [^R0011].
- A supersaturated Cu solid solution in Al gave the highest measured critical resolved shear stress among the microcrystal microstructures, with average flow shear stress of 130-150 MPa and spread of about 50 MPa [^R0010].

### Al-Mg and AA5754
- Strength and formability of non-heat-treatable Al-Mg (5xxx) sheet alloys are based on solid-solution hardening by Mg additions, usually up to 5% [^R0416].
- AA5754 derives its strength from solid solution strengthening, with magnesium atoms interacting with dislocations and inhibiting dynamic recovery during straining [^R0291].
- High strain hardening from Mg additions helps stabilize the sheet during stretch forming and avoids local necking [^R0416].

# Equations
- Solid solution strength: $\tau_{ss} = H X_{Cu}^{n}$ [^R0010][^R0011]
  - $\tau_{ss}$: solid solution strength (shear strength increment)
  - $X_{Cu}$: weight fraction of dissolved Cu
  - $H$: fitted constant, 22 MPa in the Al-Cu sources
  - $n$: fitted exponent, 1 for Al-Cu

# Practical guidance
- Mg additions to Al-Mg (5xxx) sheet alloys, usually up to 5%, are used to obtain strength and formability together with high strain hardening that stabilizes the sheet against local necking [^R0416].

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)
- [orowan looping](/hardening_microstructure/orowan-looping.md)
- [guinier-preston zone](/hardening_microstructure/guinier-preston-zone.md)
- [precipitation strengthening](/hardening_microstructure/precipitation-strengthening.md)
- [dislocation precipitate interaction](/hardening_microstructure/dislocation-precipitate-interaction.md)
- [room temperature recovery](/hardening_microstructure/room-temperature-recovery.md)
- [precipitation hardening](/hardening_microstructure/precipitation-hardening.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [n-value](/plasticity/n-value.md)

[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 12, 13, 14
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 97, 98
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 2
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 15
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 15
