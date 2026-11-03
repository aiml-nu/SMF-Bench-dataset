---
type: Defect
title: sheet metal scrap
description: Sheet metal scrap is the material trimmed off blanks during blanking and stamping, and it is a major driver of environmental impact and cost for formed parts.
tags:
- scrap
- material yield
- blanking
- nesting
- sustainability
- stamping
sources:
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet metal scrap is the sheet lost in blanking and trimming during stamping. It is the material trimmed off blanks and is not contained in the final part. Reducing it is described as the main sustainability lever for forming processes.[^R0542][^R0541]

# Key facts

### Environmental impact
- Sheet metal dominates the environmental impacts of stamped aluminum hood and tailgate parts because much of the stock sheet is scrapped during blanking and trimming.[^R0542]
- Material yields were 56% for the hood and 31% for the tailgate.[^R0542]
- For batch sizes above about 90 parts of a 1.5 m2, 1.5 mm aluminum part, sheet metal dominates the CED, so reducing scrap is the priority for lowering environmental impacts at high volume.[^R0542]
- Scrapped sheet impacts for drawing dwarf the press electrical energy impacts, so sustainability research should focus on reducing sheet scrap through die and blank shape innovations.[^R0541]

### Cost
- Scrap sheet is sold back, and the rebate from selling scrap reduces the net financial burden of sheet metal, though it remains an important cost.[^R0542]

### Yield values
- A default material yield of 0.52 can be assumed, equal to a 65% blank-to-part yield multiplied by an 80% blanking yield.[^R0542]

### Recovery routes
- Reusing offcuts to form smaller parts, as done by a steel company reusing around 10,000 t of automotive scrap per year, is an alternative to melting scrap.[^R0541]

# Equations
- Environmental impact of sheet metal per part: $I_{sheet} = \frac{X}{\alpha} T \rho_{metal} [i_{sheet} + i_{galv}]$[^R0542], where $X$ is the part surface area on one side (m2), $T$ is thickness (m), $\alpha$ is material yield, $\rho_{metal}$ is density (kg/m3), $i_{sheet}$ is production impact per kg, and $i_{galv}$ is galvanizing impact per m2.
- Net sheet cost per part: $C_{sheet} - C_{scrap} = X T \rho_{metal}[\frac{c_{sheet}}{\alpha} - c_{scrap}\frac{1-\alpha}{\alpha}]$[^R0542], where $c_{sheet}$ and $c_{scrap}$ are new and scrap prices per kg.

# Practical guidance
- Improve yield by tessellating (nesting) blanks on stock sheet. This is common in mass production but often ignored in prototyping and low volume work.[^R0542]
- Focus on reducing sheet scrap through die and blank shape innovations.[^R0541]
- Reuse offcuts to form smaller parts as an alternative to melting scrap.[^R0541]

# Related concepts

- [material yield](/economics_sustainability/material-yield.md)
- [blanking](/tooling_equipment/blanking.md)
- [trimming](/quality_defects/trimming.md)
- [blank holder](/tooling_equipment/blank-holder.md)
- [stamping](/tooling_equipment/stamping.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 18
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 6, 7, 9, 10
