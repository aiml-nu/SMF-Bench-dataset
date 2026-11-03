---
type: Property
title: global warming potential
description: Life cycle climate impact metric expressed as kg CO2 equivalent over a 100-year horizon, used to compare materials and manufacturing routes.
tags:
- gwp
- life cycle assessment
- carbon footprint
- aluminum
- steel
- mega-casting
sources:
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0549
  resource: /references/R0549.md
  title: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Global warming potential (GWP) is a measure of climate impact expressed in kg CO2 equivalent over a 100-year time horizon. In the notes it is used alongside energy and health metrics as a life cycle greenhouse gas indicator (GWP-100, kg CO2eq/kg). It is used to compare mega-casting and stamped steel parts.

# Key facts

### Method
- GWP is measured in kg CO2 equivalent over a 100-year time horizon using IMPACT2002+ [^R0541]

### Material carbon intensity
- Aluminum sheet has a much higher carbon intensity than low carbon steel sheet [^R0541]
- Generic aluminum: about 15.5 kg CO2e/kg [^R0541]
- Low carbon steel sheet: about 2.5 kg CO2e/kg [^R0541]

### Mega-casting versus stamped steel
- Cradle-to-gate GWP-100 for a mega-casting is about 9.7 kg CO2eq/kg with USA average grid [^R0549]
- Cradle-to-gate GWP-100 for a mega-casting is about 23.5 kg CO2eq/kg with China average grid [^R0549]
- Cradle-to-gate GWP of a mega-casted aluminum part is estimated at about 100%-380% higher than an average stamped steel part [^R0549]

# Equations
- GWP-100 expressed as kg CO2eq per kg of material or part, where kg CO2eq is the CO2-equivalent mass over a 100-year horizon, and kg is the mass of the material or part being assessed. Source values are given in the Key facts above [^R0541][^R0549]

# Practical guidance
- The notes indicate that grid electricity mix strongly affects mega-casting GWP, with the China average grid giving about 2.4 times the USA average grid value (23.5 versus 9.7 kg CO2eq/kg) [^R0549]

# Related concepts

- [cumulative energy demand](/economics_sustainability/cumulative-energy-demand.md)
- [sheet metal blank yield](/economics_sustainability/sheet-metal-blank-yield.md)
- [life cycle inventory](/economics_sustainability/life-cycle-inventory.md)
- [primary aluminum](/economics_sustainability/primary-aluminum.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 5, 7
[^R0549]: Quantifying Life Cycle Environmental Impact of Emerging Aluminum High-Pressure Die Cast (HPDC) Mega-Castings Replacing Stamped Steel Solutions (2026), p. 8
