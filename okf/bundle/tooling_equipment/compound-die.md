---
type: Equipment
title: compound die
description: A compound die performs blanking and piercing at one station in a single press stroke, producing accurate pierced blanks.
tags:
- compound die
- blanking
- piercing
- press tool
- sheet metal
- die design
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A compound die is a press tool that performs several operations, such as blanking and piercing, at one station in a single stroke. Its active components are the die block, piercing and blanking punches, and stripper. It is widely used in sheet metal industries to manufacture pierced blanks with good accuracy.[^R0402][^R0403]

# Key facts

### Accuracy and production
- Compound dies produce pierced blanks with good accuracy, and press speed is only slightly lower than for single-operation dies.[^R0402]
- Production time and labour cost per piece fall roughly in proportion to the number of operations done on one compound die.[^R0402]

### Components and life
- The life of a compound die depends mainly on its active components: die block, piercing and blanking punches, and stripper.[^R0402]

### Operation and force
- A compound die can perform blanking and piercing on the same strip in one stroke at one station.[^R0403]
- The force required equals the blanking force plus the piercing force.[^R0403]
- Example: a washer of 55 mm OD, 20 mm ID, 4 mm thick, with shear strength 620 MPa needed about 584.6 kN in a compound die, versus 428.71 kN for blanking alone in a progressive die.[^R0403]

### Design
- Traditional compound die design is manual, error-prone, and depends on highly experienced designers.[^R0402]

# Equations
- Total press force for a compound die: $F_{compound} = F_{blank} + F_{pierce}$, where $F_{compound}$ is the total press force (N), $F_{blank}$ is the blanking force (N), and $F_{pierce}$ is the piercing force (N); each is obtained from the shearing force equation.[^R0403]

# Practical guidance
- Compound dies are suited to producing pierced blanks where good accuracy is required and labour cost per piece should be reduced.[^R0402][^R0402]

# Related concepts

- [punch force](/process_design_simulation/punch-force.md)
- [die life](/tooling_equipment/die-life.md)
- [stripper](/tooling_equipment/stripper.md)
- [die block](/tooling_equipment/die-block.md)
- [die set](/tooling_equipment/die-set.md)
- [clearance](/tooling_equipment/clearance.md)
- [progressive die](/tooling_equipment/progressive-die.md)
- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [shearing force](/tooling_equipment/shearing-force.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 183, 217
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 204, 205, 212
