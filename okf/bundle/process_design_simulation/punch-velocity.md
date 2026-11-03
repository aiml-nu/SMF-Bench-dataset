---
type: Property
title: punch velocity
description: Punch velocity is the speed at which the punch moves during deep drawing, and it affects flange wrinkling, product quality and drawability.
tags:
- punch velocity
- deep drawing
- flange wrinkling
- drawability
- magnesium sheet
- FEM
sources:
- id: R0390
  resource: /references/R0390.md
  title: 'Plastic Wrinkling Investigation of Sheet Metal Product Made by Deep Forming Process: A FEM Study'
- id: R0421
  resource: /references/R0421.md
  title: 'Sheet metal forming of magnesium wrought alloys: formability and process technology'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch velocity is the speed of the punch during deep drawing. In the deep drawing simulation it was found to influence flange wrinkling and product quality [^R0390]. Its effect on drawability differs by material: it strongly reduces the limit drawing ratio of magnesium sheet at 200 C, and has a much smaller effect on AlMg4.5Mn0.4 aluminum [^R0421].

# Key facts

### Flange wrinkling and product quality
- Punch velocity was found to be responsible for flange wrinkling in the cup, according to FEM results [^R0390].
- The FEM analysis used a range of tool velocities with an analysis end time of 3E-03 s [^R0390].

### Drawability
- Punch velocity has a considerable negative effect on the limit drawing ratio of magnesium at 200 C [^R0421].
- Punch velocity has a much smaller effect on the limit drawing ratio of AlMg4.5Mn0.4 aluminum [^R0421].
- Higher punch speed reduces the drawability of magnesium sheet [^R0421].

# Practical guidance
- Control punch velocity when drawing magnesium sheet at elevated temperature, since higher speed lowers its drawability [^R0421].
- Select a tool velocity range with care in FEM studies, since punch velocity was linked to flange wrinkling [^R0390].

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0390]: Plastic Wrinkling Investigation of Sheet Metal Product Made by Deep Forming Process: A FEM Study (2014), p. 1, 3
[^R0421]: Sheet metal forming of magnesium wrought alloys: formability and process technology (2001), p. 3
