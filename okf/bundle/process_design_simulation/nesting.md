---
type: Operation
title: nesting
description: Nesting is the layout of blank outlines on sheet or coil so they fit together with minimum gap and minimum scrap.
tags:
- nesting
- blanking
- scrap
- material utilisation
- blank layout
- sheet metal
sources:
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
- id: R0548
  resource: /references/R0548.md
  title: 'Lec 18 : Sheet metal forming: Stock Layout-Nesting'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Nesting is the arrangement of blank outlines on sheet or coil, with chosen orientation and spacing, so that the blanks occupy minimum space and minimum scrap remains. Blanks are arranged to tessellate with minimal gaps, because gaps between blanks produce blanking scrap [^R0548][^R0540]. Nesting may first be done on paper with pencil [^R0548].

# Key facts

### Scrap and utilisation
- The majority of blanking scrap comes from nesting inefficiencies, i.e. gaps between blank shapes that do not nest perfectly on the coil [^R0540].
- Most blanking scrap on the case study fender came from nesting inefficiency [^R0540].
- Nesting is a method to reduce scrap by fitting blanks so that they occupy minimum space [^R0548].

### Shape and orientation effects
- Rectangular and square blanks cut with cut-off dies can nest with zero scrap, whereas irregular shapes leave leading and trailing edge scrap [^R0548].
- Tipping or turning odd-shaped blanks upside down so that edges of similar contour match reduces scrap and increases utilisation compared with plain orientation [^R0548].
- Round blanks nest poorly; a single row leaves the lowest utilisation, and adding a second or third row of blanks on a wider strip improves utilisation [^R0548].

### Algorithm limits
- Nesting algorithms are converging on the maximum possible utilisation for small part numbers, so further algorithm development is unlikely to give large gains [^R0540].
- Nesting algorithms have been used to optimise yield for different part shapes, but their motivation has been material cost rather than energy or CO2 savings [^R0535].

### Coil variety
- A high number of coil types prevents nesting multiple parts together; tailored welded blanks can improve nesting where material selection cannot be rationalised [^R0540].

# Practical guidance
- Improving nesting in practice is more promising through part design for nesting, or by allowing flexible blank orientation via blank unloading equipment, than through further algorithm development [^R0540].
- Tipping or turning odd-shaped blanks so that edges of similar contour match reduces scrap [^R0548].
- Adding further rows of round blanks on a wider strip improves utilisation [^R0548].

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [yield loss](/economics_sustainability/yield-loss.md)
- [tailor welded blank](/hardening_microstructure/tailored-welded-blank.md)
- [process scrap](/economics_sustainability/process-scrap.md)
- [blank shape](/process_design_simulation/blank-shape.md)
- [material utilisation](/economics_sustainability/material-utilization.md)
- [stock layout](/process_design_simulation/stock-layout.md)
- [yield](/economics_sustainability/yield.md)
- [scrap](/economics_sustainability/scrap.md)
- [cut-off die](/tooling_equipment/cut-off-die.md)
- [blanking die](/tooling_equipment/blanking-die.md)

[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 2
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 10, 21, 23, 36, 47, 54
[^R0548]: Lec 18 : Sheet metal forming: Stock Layout-Nesting (2025), p. 4, 5, 6
