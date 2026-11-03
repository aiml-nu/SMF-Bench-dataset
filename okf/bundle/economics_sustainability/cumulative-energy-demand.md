---
type: Property
title: cumulative energy demand
description: Cumulative energy demand (CED) is the total primary, or embodied, energy invested in making a material, part or process, reported in MJ and used as an environmental metric.
tags:
- energy
- embodied energy
- life cycle
- environmental impact
- sheet metal
- metrics
sources:
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
- id: R0549
  resource: /references/R0549.md
  title: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cumulative energy demand (CED) is the total primary, or embodied, energy invested in producing a material or running a forming process, reported per part or per kilogram of material. It is also known as primary or embodied energy and is expressed in MJ, which distinguishes it from metered electricity in kWh [^R0541]. It is used as an environmental impact metric over a product's life cycle [^R0549].

# Key facts

### Dominant contributors
- Across the drawing, fluid cell forming, superplastic forming and incremental sheet forming case studies, the sheet metal is the dominant contributor to CED [^R0541].
- Sheet metal production dominates CED per part in stretch forming, and much of the sheet is ultimately scrapped [^R0541].

### Material comparisons
- Steel sheet requires only about 20% of the primary energy needed to make aluminum sheet [^R0541].
- Aluminum sheet (about 180 MJ/kg) has embodied energy roughly six times that of low carbon steel sheet (31.3 MJ/kg) [^R0542].
- Stamped steel sheet input has a CED total of about 31.2 MJ/kg, so mega-casting total energy is roughly 150%-260% higher than stamped steel [^R0549].

### Process and grid values
- Zinc die production has a CED of 16.4 MJ per kg of cast die, and machining averages about 10 MJ per kg removed [^R0542].
- Cradle-to-gate CED total for a mega-casting is about 153 MJ/kg with the USA grid and 220 MJ/kg with the China grid [^R0549].
- The sources disagree on scale of the sheet metal share: one reports sheet metal as dominant across several case studies, while the mega-casting figures show grid mix changing the total by about 44% [^R0541][^R0549].

# Equations
- Electricity CED conversion: a value of 13 MJ/kWh corresponds to a conversion efficiency of 28% [^R0541].
- CED per kilogram of material: $\text{CED} = E_{\text{total}}/m$, where $E_{\text{total}}$ is total primary energy over the life cycle in MJ and $m$ is mass in kg (reported unit MJ/kg) [^R0542][^R0549].

# Practical guidance
- When comparing incremental sheet forming materials, account for the much higher primary energy of aluminum relative to steel [^R0541].

# Related concepts

- [sheet metal scrap](/economics_sustainability/sheet-metal-scrap.md)
- [global warming potential](/economics_sustainability/global-warming-potential.md)
- [material yield](/economics_sustainability/material-yield.md)
- [press electricity](/economics_sustainability/press-electricity.md)
- [sheet metal blank yield](/economics_sustainability/sheet-metal-blank-yield.md)
- [recycled content method](/economics_sustainability/recycled-content-method.md)
- [life cycle assessment](/economics_sustainability/life-cycle-assessment.md)
- [primary aluminum](/economics_sustainability/primary-aluminum.md)
- [electricity grid mix](/economics_sustainability/electricity-grid-mix.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 4, 5, 7, 12, 13
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 4, 7
[^R0549]: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions (2026), p. 7, 8
