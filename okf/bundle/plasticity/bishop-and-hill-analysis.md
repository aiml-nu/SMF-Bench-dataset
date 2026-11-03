---
type: Model
title: bishop and hill analysis
description: Analysis converting polycrystal or crystal compressive stress-strain data into crystallographic shear stress and shear strain using work equivalence over active slip systems.
tags: []
sources:
- id: R0116
  resource: /references/R0116.md
  title: Plane-strain compression of aluminum crystals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analysis converting polycrystal or crystal compressive stress-strain data into crystallographic shear stress and shear strain using work equivalence over active slip systems.

# Key facts

- The analysis equates the external work per unit volume to the sum of slip-system shear stress times shear strain, assuming equal critical shear stress on all active systems.[^R0116]
- Only certain stress states (combinations of stress components) activate five or more slip systems, and the operative state is the one giving the largest orientation factor M by the principle of maximum virtual work.[^R0116]
- For randomly oriented f.c.c. polycrystals in plane strain, Bishop and Hill give M = 3.30, which fit the present data better than the value 3.53 from the von Mises criterion with Taylor factor 3.06.[^R0116]

# Equations

- $\tau = \sigma / M$ — Resolved shear stress tau from compressive stress sigma divided by orientation factor M.[^R0116]
- $\gamma = M \epsilon$ — Shear strain gamma from compressive strain epsilon times orientation factor M.[^R0116]
- $dw = \tau \, d\gamma = \sigma \, d\epsilon$ — Work balance per unit volume; tau and gamma are shear stress and shear strain on slip systems, sigma and epsilon are normal stress and strain.[^R0116]

# Related concepts

- [taylor factor](/plasticity/taylor-factor.md)
- [texture hardening](/hardening_microstructure/texture-hardening.md)
- [plane strain compression](/testing_characterisation/plane-strain-compression.md)

[^R0116]: Plane-strain compression of aluminum crystals (1966), p. 2, 3, 4, 5
