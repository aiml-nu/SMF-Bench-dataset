---
type: Property
title: attack angle
description: The entry angle between the workpiece and the roller in flow forming, which governs the contact area, the rolling versus extrusion balance, surface quality and process efficiency.
tags:
- flow forming
- attack angle
- contact area
- roller
- surface waviness
- process efficiency
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The attack angle is the entry angle from the workpiece to the roller in flow forming, also called the attack angle, while the trailing angle is the exit or planishing angle. It sets the ratio of circumferential to axial contact and therefore influences the balance between rolling and extrusion behaviour. It also affects surface waviness and process efficiency.[^R0076][^R0487]

# Key facts

### Contact area and deformation components
- Increasing the attack angle reduces the overall contact area while the Axy component increases.[^R0076]
- The rolling component Ayz is more sensitive to attack angle than to mandrel radius.[^R0076]
- The axial tangential component Axz remained unaffected by changes in attack angle in the sensitivity analysis.[^R0076]

### Contact ratio and tube quality
- Increasing the attack angle increases the circumferential-to-axial contact ratio.[^R0487]
- A higher ratio favours axial flow and keeps tube circularity, while a small ratio causes geometric inaccuracy.[^R0487]
- Very large contact ratios produce wave-like surfaces and thickness differences.[^R0487]

### Power and efficiency
- Too large an attack angle increases required power and reduces efficiency.[^R0487]

### Dependence on process parameters
- The optimal attack angle decreases with larger roller diameter and friction factor.[^R0487]
- The optimal attack angle increases with larger feed rate, reduction and initial wall thickness (Ma).[^R0487]

# Practical guidance
- Choose the attack angle so that the circumferential-to-axial contact ratio is high enough to favour axial flow and keep circularity, without becoming so large that waviness, thickness differences, and extra power demand appear.[^R0487]
- Adjust the optimal attack angle with the process variables: lower it for larger roller diameter or friction, and raise it for larger feed rate, reduction or initial wall thickness.[^R0487]

# Related concepts

- [roller contact area](/process_design_simulation/roller-contact-area.md)
- [roller nose radius](/tooling_equipment/roller-nose-radius.md)
- [pitch](/process_design_simulation/progression.md)
- [flow forming](/plasticity/flow-forming.md)
- [bulging](/tooling_equipment/bulging.md)
- [feed rate](/process_design_simulation/feed-rate.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 2, 9, 10
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 15
