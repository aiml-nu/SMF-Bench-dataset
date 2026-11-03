---
type: Model
title: molten layer dynamics
description: Time-dependent analytical model of the liquid layer at the kerf end, explaining intermittent melt ejection, striations and dross.
tags: []
sources:
- id: R0355
  resource: /references/R0355.md
  title: Dynamic Phenomena and Quality Defects in Laser Cutting
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time-dependent analytical model of the liquid layer at the kerf end, explaining intermittent melt ejection, striations and dross.

# Key facts

- Steady-state laser cutting theories neglect time dependence; the intermittent ejection cycle of the molten layer explains the striation pattern and adherent material.[^R0355]
- The gas shear stress on the melt accelerates it downward; the melt must reverse at the bottom, forming a closed loop of flow.[^R0355]
- Calculated off-time for 8 mm steel at 2 m/s and 3 kW was about 0.0076 s and on-time about 0.0028 s; predicted mass loss was 0.00092 kg/s versus 0.0008 kg/s mass gain from melting.[^R0355]
- The main causes of intermittent ejection are relatively weak friction between gas flow and the melt surface and dominant surface tension.[^R0355]

# Equations

- $T_{off}=\frac{1}{p_{\sigma}/s}\cdot\sqrt{\dots}$ — Time until starvation pressure equals surface tension; the source gives this only as a garbled expression, so use the ratio form: time until starvation pressure reaches surface tension, scaled by layer thickness s.[^R0355]
- $T_{on}=\frac{d}{v_{melt}}$ — Duration of melt outflow, equal to the time for melt to traverse the layer thickness d at speed v_melt.[^R0355]
- $f_{meltflow}=\frac{1}{T_{off}+T_{on}}$ — Frequency of the ejection cycle, from off-time T_off and on-time T_on.[^R0355]
- $\frac{dm_{melt}}{dt}=\rho_{melt}\,s\,w\,v_{melt}\,T_{on}\,f_{meltflow}$ — Average mass loss rate of the molten body by ejection, with s layer thickness, w kerf width.[^R0355]
- $\frac{dm_{solid}}{dt}=\rho_{melt}\,w\,d\,v$ — Rate at which solid material is melted at the cutting front, v the cutting speed.[^R0355]

# Related concepts

- [surface tension](/plasticity/surface-tension.md)
- [starvation pressure](/quality_defects/starvation-pressure.md)
- [striation](/quality_defects/striation.md)
- [dross](/quality_defects/dross.md)
- [laser cutting](/tooling_equipment/laser-cutting.md)

[^R0355]: Dynamic Phenomena and Quality Defects in Laser Cutting (2011), p. 1, 2, 3, 4
