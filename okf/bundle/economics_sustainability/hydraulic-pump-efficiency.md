---
type: Property
title: hydraulic pump efficiency
description: Ratio of delivered hydraulic power to input shaft power of a piston pump; losses come from mechanical friction and volumetric leakage, compressibility and pumping resistance.
tags: []
sources:
- id: R0539
  resource: /references/R0539.md
  title: Analytical energy dissipation in large and medium-sized hydraulic press
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of delivered hydraulic power to input shaft power of a piston pump; losses come from mechanical friction and volumetric leakage, compressibility and pumping resistance.

# Key facts

- Mechanical losses in piston pumps come from friction between cylinder block and valve plate, piston, shaft and slipper/friction disc, while volumetric losses come from internal high-pressure leakage, oil compressibility and pumping resistance.[^R0539]
- Pump losses depend on outlet pressure, rotational speed and control mode.[^R0539]
- The pumping energy loss in the case study was about 402 kJ per cycle across six variable plunger pumps.[^R0539]

# Equations

- $P^{w}_{MH}(p,n,c)=P^{w}_{mec}+P^{w}_{vol}$ — Mechanical-to-hydraulic unit loss equals mechanical loss plus volumetric loss, as functions of outlet pressure p, speed n and control mode c.[^R0539]
- $E_{pump\ loss}=\int \left(\frac{1-\eta_{pump}}{\eta_{pump}}\right)p\,q\,dt$ — Pump energy loss equals the hydraulic output power p q times (1 minus efficiency) over efficiency, integrated over time; eta is pump efficiency, p outlet pressure, q flow.[^R0539]

# Related concepts

- [electric motor efficiency](/economics_sustainability/electric-motor-efficiency.md)
- [load and drive mode matching](/economics_sustainability/load-and-drive-mode-matching.md)

[^R0539]: Analytical energy dissipation in large and medium-sized hydraulic press (2015), p. 3, 6
