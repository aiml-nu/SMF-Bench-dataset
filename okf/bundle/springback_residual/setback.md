---
type: Equation
title: setback
description: The distance from the mold line to the bend tangent line, used to compute flat lengths for open and closed bends with angles other than 90 degrees.
tags: []
sources:
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The distance from the mold line to the bend tangent line, used to compute flat lengths for open and closed bends with angles other than 90 degrees.

# Key facts

- For an open 45 degree bend in 0.050 inch material with a 3/16 inch radius, setback was computed as 0.098 inch using K-factor 0.41421.[^R0192]
- For a closed 135 degree bend with the same material and radius, setback was computed as about 0.57 inch using K-factor 2.4142.[^R0192]
- For a 90 degree bend, setback equals the bend radius plus material thickness; for other angles it is the K-factor times the sum of radius and thickness.[^R0192]
- When a part has more than one bend, setback is subtracted for each bend when computing flat lengths.[^R0192]

# Equations

- $SB = K(R + T)$ — Setback SB equals K-factor K times the sum of bend radius R and material thickness T.[^R0192]
- $Flat = MLD - SB$ — Flat length equals the mold line dimension MLD minus the setback SB.[^R0192]
- $SB = K\,(R+T)$ — Setback; K is the K-factor (1 for a 90 degree bend), R inside bend radius, T material thickness[^R0192]
- $Flat = MLD - SB$ — Flat length equals mold line dimension minus setback[^R0192]

# Related concepts

- [k-factor](/springback_residual/k-factor.md)
- [bend allowance](/springback_residual/bend-allowance.md)
- [total developed width](/process_design_simulation/total-developed-width.md)

[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 52, 62
