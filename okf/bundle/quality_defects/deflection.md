---
type: Defect
title: deflection
description: Deflection in sheet metal forming is the bending or flexing of a machine structure, roll or frame under load, or unwanted displacement of part areas, which distorts the formed product.
tags:
- deflection
- slip roller
- english wheel
- incremental forming
- machine frame
- rolls
aliases:
- machine overload deflection
- peripheral deflection
sources:
- id: R0219
  resource: /references/R0219.md
  title: Pexto 390/391/392 Forming Machines (Slip Roll Former) Manual
- id: R0244
  resource: /references/R0244.md
  title: Start Out Shaping Metal!
- id: R0254
  resource: /references/R0254.md
  title: What is a Metal Slip Roller?
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deflection is the bending or flexing of rolls, frames or machine structures under load during forming. In forming machines it produces distorted geometry, such as bulged cylinders, and inconsistent pressure on the work. It can also appear as unwanted displacement of the peripheral area of a formed part.

# Key facts

### Roll and machine deflection
- Overloading a forming machine causes the rolls to deflect at the centre, producing cylinders bulged in the middle [^R0219]
- Rated capacity depends on cylinder diameter and length, number of passes, material stiffness and required uniformity [^R0219]
- Wider slip roller units are designed for lighter gauge materials to minimize deflection [^R0254]

### English wheel frame
- Tightening the wheels together flexes the frame, so the more the wheels are tightened the more the frame bends rather than the sheet being pressed [^R0244]
- A thin-walled or small frame deflects more and produces inconsistent surface tension and pressure on the panel [^R0244]
- A beefy structural frame is the most important feature of an english wheel [^R0244]

### Part deflection in incremental forming
- Unwanted deflection appeared at the peripheral area of a part formed by single point incremental forming [^R0269]
- No deflection was seen in the two-sided formed part [^R0269]

# Equations
No equations are given in the source notes.

# Practical guidance
- Avoid overloading forming machines beyond rated capacity to prevent roll deflection [^R0219]
- Use a beefy structural frame on english wheels to avoid inconsistent pressure on the panel [^R0244]
- Choose lighter gauge material for wide slip rollers to minimize deflection [^R0254]
- Use two-sided forming to suppress peripheral deflection seen in single point forming [^R0269]

# Related concepts

- [slip roll former](/tooling_equipment/slip-roll-former.md)
- [forming capacity](/tooling_equipment/forming-capacity.md)
- [english wheel](/tooling_equipment/english-wheel.md)
- [stretching](/plasticity/stretching.md)
- [slip roller capacity](/tooling_equipment/slip-roller-capacity.md)
- [frame stiffness](/tooling_equipment/frame-stiffness.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [two-sided incremental sheet forming](/process_design_simulation/two-sided-incremental-sheet-forming.md)

[^R0219]: Pexto 390/391/392 Forming Machines (Slip Roll Former) Manual (), p. 1
[^R0244]: Start Out Shaping Metal! (2021), p. 2
[^R0254]: What is a Metal Slip Roller? (), p. 2
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 15, 16
