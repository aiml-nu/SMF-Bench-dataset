---
type: Economics
title: raw material cost
description: Net material cost equal to blank material cost minus the recovered value of scrap generated when the blank is cut to the component.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Net material cost equal to blank material cost minus the recovered value of scrap generated when the blank is cut to the component.

# Key facts

- Raw material cost is the blank material cost minus the revenue from scrap, where scrap is the difference between blank and component volume.[^R0544]
- Scrap value is computed with the scrap recovery percentage of the virgin material unit cost.[^R0544]

# Equations

- $\text{MaterialCost} = \text{BlankMaterialCost} - \text{ScrapValue}$ — Net raw material cost in euros.[^R0544]
- $\text{BlankMaterialCost} = \text{BlankVolume} \cdot \text{Density} \cdot \text{UnitaryCost}$ — Cost of the virgin blank; UnitaryCost is euro per kg and density is mass per volume.[^R0544]
- $\text{ScrapValue} = \text{ScrapVolume} \cdot \text{Density} \cdot \text{UnitaryCost} \cdot \text{ScrapRecoveryPercent} / 100$ — Revenue from scrap, with ScrapRecoveryPercent as the percent of unit cost recovered.[^R0544]
- $\text{ComponentVolume} = \text{StampingArea} \cdot \text{SheetmetalThickness}$ — Volume of the finished part approximated as front-skin area times thickness.[^R0544]

# Related concepts

- [sheet metal blank](/process_design_simulation/sheet-metal-blank.md)
- [step distance](/process_design_simulation/step-distance.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 8
