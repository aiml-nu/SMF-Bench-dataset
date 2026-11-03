---
type: Property
title: punch load
description: Punch load is the force the punch must apply during forming, such as V-die bending, and depends on stroke, die radius, lubrication, punch radius, speed and material hardening.
tags:
- punch load
- forming force
- v-die bending
- punch stroke
- die radius
- lubrication
sources:
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch load is the force applied by the punch during forming. In V-die bending it depends on lubrication, punch and die radii, punch speed and material hardening. It increases with punch stroke and depends on die radius.[^R0360][^R0393]

# Key facts
### Effect of stroke and displacement
- A higher load is required for a greater punch stroke.[^R0360]
- Excessive punch displacement and load should be avoided so the sheet does not penetrate the punch and die.[^R0360]

### Effect of die and punch geometry
- As the die radius increases, punch load decreases.[^R0360]
- Punch load increases when the punch radius increases.[^R0393]
- Punch load is constant when punch width varies.[^R0393]

### Effect of process and material
- Punch load increases when lubrication or punch speed increases.[^R0393]
- Punch load increases when the strain hardening exponent decreases.[^R0393]
- Punch load decreases slightly as normal anisotropy increases.[^R0393]

# Practical guidance
- Avoid excessive punch displacement and load so the sheet does not penetrate the punch and die.[^R0360]

# Related concepts

- [die radius](/tooling_equipment/die-radius.md)
- [punch stroke](/process_design_simulation/punch-stroke.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 8, 10
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 3
