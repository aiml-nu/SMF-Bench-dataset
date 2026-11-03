---
type: Property
title: embodied energy
description: Embodied energy is the total primary energy needed to produce a material or product across its supply chain, and it rises sharply for finished parts because of fabrication yield losses.
tags:
- embodied energy
- sustainability
- aluminium
- steel
- life cycle
- energy
sources:
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
- id: R0538
  resource: /references/R0538.md
  title: 'Mapping the Global Flow of Aluminum: From Liquid Aluminum to End-Use Goods'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Embodied energy is the cumulative primary energy needed to produce a material or product, evaluated across the supply chain. It is expressed per tonne of product and is much higher for finished parts than for liquid metal because of yield losses in fabrication. The supply chain exergy analysis is comparable to it.[^R0535][^R0537]

# Key facts

### Liquid metal
- Liquid steel with 20% scrap content has embodied energy of about 14 GJ/t.[^R0535]
- Liquid aluminium has embodied energy of about 86 to 100 GJ/t depending on scrap content (40-50%).[^R0535]
- Higher scrap content lowers the embodied energy of liquid metal, since less primary metal is needed.[^R0535]

### Finished parts
- Finished car door panels have embodied energy of about 42 GJ/t (steel door).[^R0535]
- Aluminium beverage cans have embodied energy of about 210 to 220 GJ/t.[^R0535]
- A wing skin panel reaches about 1500 GJ/t due to machining losses.[^R0535]

### Aluminium production and recycling
- Electrolysis is far more energy intensive than scrap melting for aluminium.[^R0538]
- Scrap melting with no sweetener is about 10 GJ/t versus about 170 GJ/t for electrolysis; with 25% sweetener the total rises to about 53 GJ/t, so dilution erodes the recycling advantage.[^R0538]
- Hall-Heroult electrolysis uses 3.5% of global electricity.[^R0538]
- About 80% of aluminium industry CO2 emissions occur in upstream production (bauxite mining, alumina refining, smelting, scrap melting, ingot casting).[^R0538]

### Incremental forming supply chain
- Aluminum production dominates exergy input, accounting for 96 to 98% of input exergy for incremental forming.[^R0537]
- Electric power supply was assumed to have an efficiency of about 42%, which increases upstream exergy inputs.[^R0537]
- Aluminum production dominates CO2 emissions of incremental forming at about 15.9 kg CO2 per part.[^R0537]

# Equations
- Embodied energy per tonne of product: $E_{emb} = \frac{E_{total}}{m}$, where $E_{total}$ is cumulative primary energy across the supply chain (GJ) and $m$ is product mass (t). This relation is a plain restatement of the per-tonne definition in the notes.[^R0535]

# Practical guidance
- Increase scrap content to lower the embodied energy of liquid metal, but account for dilution effects, since sweetener addition raises the total energy of recycled aluminium.[^R0535][^R0538]

# Related concepts

- [yield](/economics_sustainability/yield.md)
- [cumulative energy](/economics_sustainability/cumulative-energy.md)
- [liquid metal production](/economics_sustainability/liquid-metal-production.md)
- [recycled content](/economics_sustainability/recycled-content.md)
- [exergy analysis](/economics_sustainability/exergy-analysis.md)
- [die set](/tooling_equipment/die-set.md)
- [sweetener dilution](/economics_sustainability/sweetener-dilution.md)
- [electrolysis](/economics_sustainability/electrolysis.md)
- [scrap recycling](/economics_sustainability/scrap-recycling.md)

[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 6, 7
[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 6, 7
[^R0538]: Mapping the Global Flow of Aluminum: From Liquid Aluminum to End-Use Goods (2013), p. 21, 30
