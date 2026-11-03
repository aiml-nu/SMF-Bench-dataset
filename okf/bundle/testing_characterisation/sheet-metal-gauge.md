---
type: Property
title: sheet metal gauge
description: Sheet metal gauge is a non-linear, non-metric legacy numbering shorthand for sheet thickness, where higher numbers mean thinner metal and the thickness for a given number depends on the material and gauge standard.
tags:
- sheet metal
- gauge
- thickness
- material specification
- gauge chart
- bead rolling
sources:
- id: R0162
  resource: /references/R0162.md
  title: '36" Motorized Bead Roller Instructions (Item #22965)'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0229
  resource: /references/R0229.md
  title: Sheet Metal Gauge Chart (Complete Thickness Guide for Steel, Stainless & Aluminum)
- id: R0230
  resource: /references/R0230.md
  title: Sheet Metal Gauge Chart
- id: R0231
  resource: /references/R0231.md
  title: 'Sheet Metal Gauge Chart: Complete Steel, Stainless & Aluminum Guide'
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
- id: R0233
  resource: /references/R0233.md
  title: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass
- id: R0236
  resource: /references/R0236.md
  title: 'Sheet Metal Thickness Gauge Charts: A No-Nonsense Guide for Engineers'
- id: R0253
  resource: /references/R0253.md
  title: What Is Sheet Metal Gauge?
- id: R0256
  resource: /references/R0256.md
  title: 'Steel Gauge Thickness Explained: From 7 to 20 Gauge'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet metal gauge is a legacy, non-metric and non-standard numbering shorthand for sheet thickness. It is not a unit, and the same gauge number maps to different thicknesses depending on the metal and the gauge standard used. A higher gauge number generally means thinner sheet, and the relationship is not linear. Actual thickness must be read from a material-specific gauge chart.

# Key facts

### General convention
- Higher gauge numbers mean thinner sheet and lower gauge numbers mean thicker sheet; for example, 10 gauge is thicker than 18 gauge, which is thicker than 20 gauge [^R0253][^R0256][^R0236]
- The relationship between gauge number and thickness is non-linear [^R0232][^R0236]
- Gauge is an inverse numbering system [^R0231]
- Sheet metal thickness is called gauge, ranging from 8 to 30 [^R0192]
- The gauge system most likely originated in the British wire industry, where gauge numbers originally described wire diameter [^R0230]
- Lower gauge numbers are thicker and resist deflection better, so strength increases as gauge number decreases [^R0253]

### Material dependence
- Gauge numbers are not fixed physical units; the same gauge number corresponds to different thicknesses for different metals [^R0229][^R0230][^R0236]
- 18 gauge mild steel is 0.0478 in (1.21 mm), 18 gauge stainless steel is 0.0500 in (1.27 mm), and 18 gauge aluminum is 0.0403 in (1.02 mm) [^R0253][^R0230]
- 16 gauge aluminum is thinner than 16 gauge steel [^R0256]
- A 16 gauge steel sheet is not the same thickness as a 16 gauge aluminium sheet, so the material must always be specified with the gauge [^R0236]
- The same gauge number also differs for steel, stainless steel, aluminum and copper because different gauge systems were developed independently [^R0231]

### Gauge standards
- There is no single universal gauge standard [^R0232]
- Ferrous metals use Manufacturers' Standard Gauge (MSG); non-ferrous metals such as aluminum, brass and copper use Brown & Sharpe / American Wire Gauge (AWG) [^R0232]
- Other systems include Steel wire gauge (SWG) and the U.S. Standard Gauge and Birmingham Gauge, which are among the most commonly used [^R0231][^R0256]

### Accuracy and conversion
- Gauge has no direct relation to actual thickness and must be converted with a gauge chart to get inches or millimetres [^R0230]
- A material-specific gauge conversion table is required; a universal conversion should not be used [^R0229][^R0253]
- Gauge-to-thickness tables list actual thickness in inches with millimetre equivalents for each material [^R0233]
- Gauge is based on weight-per-area standards rather than physical thickness [^R0229]
- Chart values are nominal, and actual thickness varies within the tolerances of each gauge [^R0230]
- Gauge charts are a reference only; actual thickness may vary by supplier, standard, or fabrication method [^R0236]
- Thickness in mil is 0.001 inch; a 20 gauge carbon steel sheet is about 0.036 inch (36 mil), so gauge numbers must not be confused with mil values [^R0231]
- Gauge is not a mathematical formula [^R0231]

### Related sheet and plate terms
- Plate is metal thicker than 6 mm or 0.25 inch [^R0192]

# Practical guidance
- Specify thickness in millimetres or decimal inches for precision work rather than gauge [^R0231][^R0232]
- Always state the material together with the gauge number, and check the material when working from a gauge callout [^R0233][^R0236]
- Confirm actual thickness with the supplier, since gauge is not a precise metric measurement [^R0232][^R0236]
- Bead rolling limits on this machine: maximum working thickness is 16 gauge for mild steel and 14 gauge for aluminum [^R0162]
- Mild steel thinner than 20 gauge, and thin or soft aluminum, are not recommended because the dies cut through the material [^R0162]
- Stainless steel, high carbon steel, copper and brass are not recommended for bead rolling with this machine [^R0162]

# Related concepts

- [stainless steel](/hardening_microstructure/stainless-steel.md)
- [galvanized steel](/tooling_equipment/galvanized-steel.md)
- [brown and sharpe gauge](/testing_characterisation/brown-and-sharpe-gauge.md)
- [sheet metal thickness](/formability_failure/sheet-metal-thickness.md)
- [sheet thickness tolerance](/testing_characterisation/sheet-thickness-tolerance.md)
- [mild steel](/economics_sustainability/mild-steel.md)
- [aluminum sheet](/plasticity/aluminum-sheet.md)
- [bead rolling](/tooling_equipment/bead-rolling.md)
- [die tensioning](/tooling_equipment/die-tensioning.md)
- [material hardening](/hardening_microstructure/material-hardening.md)
- [sheet metal forming](/plasticity/sheet-metal-forming.md)
- [manufacturers standard gage](/testing_characterisation/manufacturers-standard-gage.md)

[^R0162]: 36" Motorized Bead Roller Instructions (Item #22965) (), p. 2, 10
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 1
[^R0229]: Sheet Metal Gauge Chart (Complete Thickness Guide for Steel, Stainless & Aluminum) (), p. 1, 22
[^R0230]: Sheet Metal Gauge Chart (2018), p. 1, 2, 3, 4, 8
[^R0231]: Sheet Metal Gauge Chart: Complete Steel, Stainless & Aluminum Guide (2026), p. 2, 5, 15, 22
[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 1, 2, 10
[^R0233]: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass (), p. 1
[^R0236]: Sheet Metal Thickness Gauge Charts: A No-Nonsense Guide for Engineers (2025), p. 1, 2, 3, 27
[^R0253]: What Is Sheet Metal Gauge? (), p. 1, 7, 8, 9
[^R0256]: Steel Gauge Thickness Explained: From 7 to 20 Gauge (2025), p. 1, 2, 4
