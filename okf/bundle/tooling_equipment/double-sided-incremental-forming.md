---
type: Process
title: double-sided incremental forming
description: Double sided incremental forming is a die-less process in which a clamped sheet is locally deformed by two aligned stylus tools acting on opposite faces along programmed toolpaths.
tags:
- incremental forming
- double sided incremental forming
- die-less forming
- sheet metal
- toolpath
- AA5754
aliases:
- double sided incremental forming
sources:
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Double sided incremental forming (DSIF) is a die-less sheet forming process in which a sheet blank clamped around its edges is gradually deformed by two strategically aligned stylus-type tools, one on each side of the sheet, that follow programmed toolpaths [^R0146]. The supporting tool on the opposite face follows the forming tool so that the sheet is kept locally supported [^R0079]. Because no geometry-specific die is required, the process avoids dedicated forming dies [^R0146].

# Key facts

### Process and capability
- DSIF can form both concave and convex shapes as well as detailed features, because two tools act on opposite sides of the sheet [^R0146].
- The two tools have multiple degrees of freedom and can be controlled independently or synchronized to achieve the desired shape [^R0146].

### Supporting tool
- The supporting tool moves with the forming tool and can apply a squeezing force that is explicitly controlled by a force control algorithm [^R0079].

### Reported trials
- In the reported trials, a 1 mm thick AA5754-O sheet was formed with forming forces typically in the range of 0-600 N [^R0079][^R0079].

# Practical guidance
- Synchronize or independently control the two tools, following programmed toolpaths, to achieve the desired shape [^R0146].

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [force control](/tooling_equipment/force-control.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [rapid freeform sheet metal forming technology](/process_design_simulation/rapid-freeform-sheet-metal-forming-technology.md)
- [toolpath generation](/process_design_simulation/toolpath-generation.md)

[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 3, 4
[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 1
