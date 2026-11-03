---
type: Model
title: life cycle assessment
description: Life cycle assessment (LCA) is a standardized method for quantifying the environmental impacts of a product, process or service across its life cycle stages, applied in sheet metal forming studies.
tags:
- life cycle assessment
- sustainability
- environmental impact
- ISO 14040
- cradle-to-gate
- sheet metal forming
aliases:
- life-cycle assessment
sources:
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0534
  resource: /references/R0534.md
  title: 'Sustainability issues in sheet metal forming processes: an overview'
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
- id: R0547
  resource: /references/R0547.md
  title: 'Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Life cycle assessment (LCA) is a systematic methodology for quantifying the environmental impact of a product, process or service across all of its life cycle phases. It follows ISO 14040 and ISO 14044 and is central to evaluating the sustainability of sheet metal forming. In forming studies it is applied to metal forming machines, stamping and alternative processes.[^R0547][^R0536][^R0534]

# Key facts

### Scope and boundaries
- LCA proceeds through goal and scope definition, life cycle inventory, life cycle impact assessment and interpretation.[^R0547]
- A cradle-to-gate LCA covers raw material extraction and production, transport to the manufacturing site and the manufacturing processes, but excludes use phase, customer transport and end-of-life disposal.[^R0547]
- Cradle-to-grave accounting covers the full life; prospective variants assess emerging technologies before they are mature.[^R0545]
- For a passenger car, the use phase typically accounts for roughly 70% to 90% of life cycle greenhouse gas emissions.[^R0534]
- Forming sustainability modelling needs to cover energy, gas emissions, material waste, lubricant use, tooling manufacture and production cost, not only the forming step itself.[^R0534]

### Impact metrics and methods
- In one stamping study, cradle-to-gate impacts were modelled in SimaPro with the ecoinvent 3.1 database using cumulative energy demand (CED), IMPACT2002+ for human health (DALYs), and global warming potential over a 100 year horizon.[^R0542]
- The recycled content approach charges impacts when they occur and gives scrap producers no credit.[^R0542]
- Another study evaluated impact with the Eco-Indicator 99 method using SimaPro 7.0 and the Ecoinvent 2.0 database, reporting single score results.[^R0406]
- Current LCA practice often relies on point-value impact intensities, whereas often only the order of magnitude is known with confidence, so uncertainty must be propagated.[^R0545]
- Prospective LCA compares an emerging technology to a base case, then scales results to national savings by market size. This implicitly assumes the technology is used wherever viable unless a cost model is included.[^R0545]

### Full versus simplified methods
- Quantitative LCA is considered more suitable for detailed studies, but it is time- and work-consuming and therefore costly.[^R0406]
- Simplified LCA methods can be tailored to specific systems or sectors while keeping the scope and methodology of the full method.[^R0406]
- Applicability of the method to the field of application was identified as the most important criterion when selecting an LCA method.[^R0406]

### Findings in sheet metal studies
- Producing steel and aluminum sheet accounts for over 10% of global anthropogenic carbon dioxide emissions.[^R0542]
- Industry accounts for about one third of global final energy use and almost 40% of energy-related CO2 emissions.[^R0536]
- A case study found aluminium has higher energy consumption, global warming potential and acidification potential in production than other compared automotive materials.[^R0534]
- A project LCA compares RAFFT with stamping and superplastic forming using part weight, energy, carbon equivalent, waste quantity and cost as metrics.[^R0146]

# Practical guidance
- Select the LCA method primarily on how well it applies to the field of application.[^R0406]
- Propagate uncertainty when impact intensities are only known to an order of magnitude.[^R0545]
- Include a cost model in prospective LCA to avoid assuming universal adoption of a technology.[^R0545]

# Related concepts

- [rapid freeform sheet metal forming technology](/process_design_simulation/rapid-freeform-sheet-metal-forming-technology.md)
- [material utilization efficiency](/economics_sustainability/material-utilization-efficiency.md)
- [specific process energy](/economics_sustainability/specific-process-energy.md)
- [press brake](/tooling_equipment/press-brake.md)
- [greenhouse gas emissions](/economics_sustainability/greenhouse-gas-emissions.md)
- [lightweighting](/economics_sustainability/lightweighting.md)
- [energy efficiency](/economics_sustainability/energy-efficiency.md)
- [material wasting](/economics_sustainability/material-wasting.md)
- [forming energy](/economics_sustainability/forming-energy.md)
- [cumulative energy demand](/economics_sustainability/cumulative-energy-demand.md)
- [global warming potential](/economics_sustainability/global-warming-potential.md)
- [sheet metal scrap](/economics_sustainability/sheet-metal-scrap.md)

[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 2
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 148, 150
[^R0534]: Sustainability issues in sheet metal forming processes: an overview (2011), p. 1, 2, 4
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 1
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 1, 2
[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 2
[^R0547]: Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study (2024), p. 2
