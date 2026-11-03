---
type: Operation
title: air bending
description: Press brake method in which the punch pushes sheet into a V-die without bottoming out, leaving an air gap, so the bend angle is set by punch depth and springback must be predicted.
tags:
- air bending
- press brake
- springback
- v-die
- bend angle
- sheet metal
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Air bending is a press brake method in which a punch presses sheet partly into a V-shaped die without bottoming out, leaving an air gap beneath the sheet. The bend angle is set by how far the punch descends rather than by the die geometry. It is described as the most common press brake method. [^R0173][^R0213]

# Key facts

### Angle control and tooling
- The bend angle is set by punch stroke, so different angles need no tooling change, but accurate punch stroke control is required. [^R0397]
- One set of dies can serve multiple bend radii or angles. [^R0173][^R0213]
- Air bend dies produce the desired geometry by three-point bending, and the bend amount is controlled by the bottoming position of the upper die. [^R0152]
- Some sources state the bend angle is set by the upper die bottoming position in three-point bending, not by die geometry. [^R0152]
- Air bending leaves air space under the sheet and gives more bend angle control than conventional V-bending. [^R0403]
- Air bending achieves moderate angle accuracy of about ±1°. [^R0180]
- Compared with bottom bending, air bending gives less accurate angles, more springback, and lower precision. [^R0173][^R0213]

### Contact and forces
- Air bending involves three-point contact through the punch tip and die edges. [^R0397]
- The sheet does not contact the die bottom. [^R0213]
- Forming forces are relatively small and air bending uses less force than bottoming. [^R0397][^R0213]
- Tonnage reference values in one guide assume air bending with an 8 times V-die. [^R0232]
- Maximum von Mises stress after the punch backs off drops markedly compared with the fully loaded stage. [^R0397]

### Springback
- Springback is high and varies by material, so angle accuracy is reduced. [^R0180][^R0173]
- Springback depends mainly on thickness and bend angle. [^R0397]
- Springback is influenced by die geometry, which differs from V-die bending. [^R0397]
- Die radius and punch radius variations were found not to significantly affect springback, because the sheet contacts the die and punch along a line. [^R0397]
- Experimental springback was measured for 1 mm and 1.5 mm steel sheets over bend angles roughly 92° to 134°. [^R0397]
- For stainless steel AISI 304 sheet of 1 mm and 2 mm thickness with a 0.8 mm punch radius and 2 mm roller radius, springback was roughly 4 to 20 degrees depending on bend angle. [^R0392]
- For a 2 mm SS304 industrial part with two successive air bends at 120 degrees, total predicted springback was about 3.8 degrees, giving a final angle of 119.8 degrees within ±0.5 degree tolerance. [^R0397]

### Process range
- Air bending is limited to about 0.5–10 mm material thickness. [^R0180]
- Most bend allowance formulae are based on the air bending process. [^R0397]
- In a roller-supported air bending case, the sheet rests on two rollers at center-to-center spacing s, and punch displacement p changes the contact point and bending angle. [^R0392]
- Simulations used plane strain elements on 50x50 mm workpieces with bend angles 112, 116 and 120 degrees and thicknesses 1 to 2.5 mm. [^R0397]

# Equations
- No equations are given in the source notes.

# Practical guidance
- For air bending, leg or flange length should be at least 4 times the thickness. [^R0180]
- Predict and compensate for springback, since recovery determines the final angle. [^R0173][^R0392]

# Related concepts

- [springback](/springback_residual/springback.md)
- [press brake](/tooling_equipment/press-brake.md)
- [bottom bending](/plasticity/bottoming.md)
- [bending](/plasticity/bending.md)
- [artificial neural network](/process_design_simulation/artificial-neural-network.md)
- [coining](/tooling_equipment/coining.md)
- [V-bending](/springback_residual/v-bending.md)
- [minimum flange length](/process_design_simulation/minimum-flange-length.md)
- [v-die opening](/tooling_equipment/v-die-opening.md)
- [press brake tonnage](/tooling_equipment/press-brake-tonnage.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [bending angle](/springback_residual/bending-angle.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 25
[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 4, 5
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 4, 15
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 6
[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 7
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 5, 7
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 2, 10, 45, 46, 48, 55, 86, 87, 91
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 220
