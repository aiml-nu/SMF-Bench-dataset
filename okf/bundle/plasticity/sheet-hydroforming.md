---
type: Process
title: sheet hydroforming
description: Sheet forming process in which pressurised fluid or a rubber bladder replaces the solid punch or female die, used to form sheet blanks with improved formability and lower tooling cost.
tags:
- sheet metal
- hydroforming
- deep drawing
- fluid forming
- tooling cost
- formability
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet hydroforming is a sheet metal forming process in which a fluid, or a rubber bladder backed by fluid pressure, replaces the solid punch or female die. Fluid pressure forms the blank against a die cavity or punch, sometimes with mechanical assistance. The process is also called hydromechanical or hydrodynamic deep drawing. [^R0152][^R0438][^R0499]

# Key facts

### Process and tooling
- Sheet hydroforming with a punch replaces the die with fluid, and with a die replaces the punch with fluid; omitting either reduces tooling cost. [^R0406]
- Sheet hydroforming replaces the solid punch or female die with a rubber bladder backed by fluid pressure. [^R0152]
- In standard hydroforming a rubber diaphragm seals the pressure chamber. [^R0406]
- Cavity hydroforming needs only one tool instead of two, lowering tooling cost compared with stamping. [^R0499][^R0499]
- Punch hydroforming is commonly known as hydromechanical deep drawing; a punch gives deeper draws with less thinning but needs a smaller press bed than a cavity die. [^R0499]
- Cavity dies suit parts with complicated surfaces with many bulges, while punches suit cylindrical parts with simple flat or curved surfaces. [^R0499]
- Modern machines can hold about ±0.002 inch on draw depth and ±2% on fluid pressure. [^R0499]

### Mechanics and friction
- In hydrodynamic deep drawing, liquid pressure presses the sheet onto the punch, and the liquid flow reduces friction, allowing the draw ratio to be increased. [^R0438]
- The liquid in the die cavity presses the sheet onto the punch, creating friction retention, while liquid flowing between die surface and sheet produces fluid lubrication that reduces friction. [^R0488]
- Compared with solid punch stretching, hydroforming gives a better strain state and deeper draws, and reduces friction between tools and blank. [^R0406]
- Hydrostatic stress from fluid pressure suppresses void growth and delays fracture initiation, improving formability. [^R0438]
- Sheet hydroforming increases the limit drawing ratio of sheet metal and can improve part quality. [^R0488]
- Die shape controls where strain localises and fracture occurs. [^R0406]

### Pressure and process variables
- Fluid pressure must be high enough to avoid wrinkling but low enough to avoid rupture. [^R0406]
- Blankholding force and liquid pressure are critical parameters that determine flange wrinkling and tearing. [^R0438]
- Liquid pressure in the die cavity is typically 30 to 150 MPa, with 200 MPa reported in some work. [^R0488]
- For a 300 mm diameter circular blank of 0.6 mm thickness, fracture occurred at the round corners between conical and hemispherical die surfaces for two die cavities, and at the centre of the blank for another under excessive pressure. [^R0406]
- Early instability pressures were about 4.90 MPa, 2.85 MPa and 5.10 MPa for the three die cavities, and predicted fracture regions matched experimental observations. [^R0406][^R0406]
- Radial displacement of the pole was predicted within about 7% of experiment across pressure levels. [^R0406]

### Advantages and limitations
- Advantages include low tooling cost, low tool wear, no surface damage, complex shape capability, deeper parts without fracture, excellent surface finish and accurate dimensions. [^R0406][^R0406][^R0152]
- Hydroforming reduces surface defects and tool cost because fewer dies are needed. [^R0438]
- Limitations are long cycle time and high tool cost. [^R0406][^R0406]
- Production efficiency is low and cost per part is high for automotive use. [^R0438]
- Sheet hydroforming can be advantageous for complicated shapes or high surface quality, especially when weld lines or part count can be reduced. [^R0499][^R0499]

### Materials
- Almost all materials used in conventional stamping can be used in sheet hydroforming, including steels, stainless steel, aluminum, magnesium and titanium alloys. [^R0488]

# Equations
- $P_{\text{instab}}$: early instability pressure, reported as about 4.90 MPa, 2.85 MPa and 5.10 MPa for the three die cavities. [^R0406][^R0406]
- $P$: liquid pressure in the die cavity, typically $30\text{ to }150\ \text{MPa}$ with $200\ \text{MPa}$ reported in some work. [^R0488]

# Practical guidance
- Suited to low part count, high-value or high surface finish parts. [^R0152][^R0499]
- Choose a punch for cylindrical parts with simple surfaces, and a cavity die for complicated surfaces with many bulges. [^R0499]
- Control blankholding force and fluid pressure together, since they govern flange wrinkling and tearing. [^R0438]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [hydromechanical deep drawing](/tooling_equipment/hydromechanical-deep-drawing.md)
- [hydroforming](/tooling_equipment/hydroforming.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [tube hydroforming](/tooling_equipment/tube-hydroforming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [necking](/formability_failure/necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [drawability](/formability_failure/drawability.md)
- [springback](/springback_residual/springback.md)
- [fluid lubrication](/tribology/fluid-lubrication.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 39
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 24, 25, 27, 67, 69, 72
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 5
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 1
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 5, 8, 32, 33, 34
