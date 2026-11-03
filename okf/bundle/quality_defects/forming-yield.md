---
type: Property
title: manufacturing yield
description: Forming yield is the fraction of input metal that becomes useful product rather than scrap or losses, equal to one minus the process scrap rate.
tags:
- forming yield
- material efficiency
- scrap rate
- aluminium
- steel
- manufacturing yield
aliases:
- forming yield
sources:
- id: R0538
  resource: /references/R0538.md
  title: 'Mapping the Global Flow of Aluminum: From Liquid Aluminum to End-Use Goods'
- id: R0549
  resource: /references/R0549.md
  title: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forming yield is the fraction of input metal mass that ends up as useful product rather than scrap or losses in a forming, casting or fabrication step. It is equivalent to one minus the process scrap rate. Stage yields differ strongly between aluminium and steel, with aluminium generally lower.

# Key facts

### Stage yields, aluminium vs steel
- Ingot casting yield for aluminium is about 88% including internally recycled scrap, versus about 94% for steel, mainly because surface scalping, sawing and batch casting defects remove more metal [^R0538] [^R0538].
- Rolling, forming and shape-casting yield for aluminium is about 73%, compared with about 92% for steel [^R0538] [^R0538].
- Shape casting yields about 67% for aluminium, due to runner, riser and gating systems; extrusion yields about 76% [^R0538] [^R0538].
- Fabrication yield for aluminium is about 82%, versus about 85% for steel, attributed to smaller and more complex aluminium components [^R0538] [^R0538].
- Average material efficiency (manufacturing yield) from cast metal to final products was about 60% for aluminium versus about 76% for steel [^R0538] [^R0538].

### Yield improvement
- Electromagnetic casting avoids mould contact and can reduce scalping, raising ingot casting yield from 88% to an estimated 92% [^R0538].
- Continuous casting such as twin-roll casting can feed cold rolling directly, avoiding ingot casting, sawing and hot rolling; it is suited to non-heat-treatable alloys [^R0538].

### Mega-casting and HPDC example
- Selected forming yields for mega-casting are 96.8% for melting, 50% for trimming, 90% for inspection, and 85% for post-processing and final inspection [^R0549].
- Trimming scrap in conventional aluminum HPDC is about 45%-50% of the casting, so aluminum input must be about 1.45-1.5 times final part weight plus about 3% melting loss [^R0549].

### Definitions in models
- Forming yield equals 1 minus the process scrap rate in percent, and is the form used in the UCSB vehicle LCA model [^R0549].

# Related concepts

- [material efficiency](/economics_sustainability/material-efficiency.md)
- [material flow analysis](/process_design_simulation/material-flow-analysis.md)
- [industrial scrap](/quality_defects/industrial-scrap.md)
- [scrap rate](/quality_defects/scrap-rate.md)
- [aluminum high-pressure die casting mega-casting](/tooling_equipment/aluminum-high-pressure-die-casting-mega-casting.md)

[^R0538]: Mapping the Global Flow of Aluminum: From Liquid Aluminum to End-Use Goods (2013), p. 7, 11, 12, 24, 27, 28, 29
[^R0549]: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions (2026), p. 5
