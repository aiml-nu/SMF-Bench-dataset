---
type: Property
title: material yield
description: Material yield is the ratio of final part mass to the mass of purchased stock sheet, reduced by blanking and trimming losses.
tags:
- material yield
- blanking
- trimming
- scrap
- sheet metal
- incremental sheet forming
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
Material yield is the ratio of the final part mass to the mass of the original stock sheet purchased. It is determined by losses during blanking and trimming. A low yield means much of the sheet becomes scrap, which increases environmental impact and cost.[^R0541][^R0542]

# Key facts

### Definition and significance
- Material yield alpha is the ratio of part mass to original sheet mass and sets how much sheet must be purchased per part.[^R0542]
- A low yield means much of the sheet becomes scrap, driving environmental impact and cost.[^R0542]

### Blanking and trimming
- Rectangular blanks were assumed to achieve 90% blanking yield, while irregular non-rectangular blanks achieve 80%, because irregular shapes are harder to tessellate.[^R0541]
- Drawing overall yield is about 52% (80% blanking yield times 65% trimming yield).[^R0541]

### Incremental sheet forming case
- In the incremental sheet forming case study only 25% of the purchased sheet ended up in the final truncated cone, a low yield the authors consider typical for ISF.[^R0541]
- At fifty parts, ISF can use more energy per part than drawing if its yield is about 30 percentage points lower.[^R0541]

# Equations
- $\eta = \frac{m_{part}}{m_{stock}}$, where $\eta$ is the overall material yield, $m_{part}$ is the final part mass, and $m_{stock}$ is the stock sheet mass.[^R0541]

# Practical guidance
- Yield can be improved by nesting blanks on the stock sheet and by avoiding blanks much larger than the final part.[^R0542]

# Related concepts

- [cumulative energy demand](/economics_sustainability/cumulative-energy-demand.md)
- [trimming](/quality_defects/trimming.md)
- [blanking](/tooling_equipment/blanking.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [sheet metal scrap](/economics_sustainability/sheet-metal-scrap.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 12, 13, 15, 17, 18
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 7, 10
