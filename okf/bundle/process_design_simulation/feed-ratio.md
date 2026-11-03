---
type: Property
title: feed ratio
description: Feed ratio is the roller axial advance per mandrel revolution, a key parameter in spinning that affects forces, wall thickness, wrinkling and fracture.
tags:
- spinning
- feed ratio
- roller feed
- mandrel speed
- wall thickness
- spinning force
sources:
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Feed ratio is the roller axial advance per mandrel revolution, defined as the roller feed rate divided by mandrel rotational speed. It is a key parameter affecting spinning forces, thickness, wrinkling and fracture. Its effect depends on the spinning configuration and on the feed range.

# Key facts

### Definition and effect on geometry
- Feed ratio is the roller feed rate divided by mandrel rotational speed, in mm per revolution.[^R0411]
- In the opposed two-roller mandrel-free configuration, increasing the feed ratio increases both wall thickness and wall angle.[^R0411]
- Increasing feed ratio shifts the thickness strain distribution from thinning toward thickening in conventional spinning.[^R0411]

### Effect on forces
- At feed ratios of 0.5 to 2.5 mm/rev the tangential force increases linearly with feed ratio.[^R0411]
- At low feed rates of 0.1 to 0.2 mm/rev the tangential force has a second-order relation with a minimum near 0.15 mm/rev.[^R0411]
- A high feed ratio generates higher forces that may cause cracking.[^R0487]

### Effect on defects
- A low feed ratio causes excessive outward material flow that thins the wall.[^R0487]

### Interaction with spindle speed and quality
- As long as the feed ratio is constant, roller feed and spindle speed can be changed without significant effect on product quality.[^R0487]
- Increasing spindle speed raises spinning force through higher deformation rate, while deformation energy per revolution tends to decrease.[^R0487]

# Equations
- $f = v_{feed} / N$, where $f$ is the feed ratio in mm per revolution, $v_{feed}$ is the roller feed rate in mm/s, and $N$ is the mandrel rotational speed in rev/s.[^R0411]

# Practical guidance
- Keep the feed ratio constant when changing roller feed and spindle speed to preserve product quality.[^R0487]
- Avoid high feed ratios to limit spinning forces and the risk of cracking, and avoid low feed ratios to limit excessive outward material flow and wall thinning.[^R0487]

# Related concepts

- [wall angle](/formability_failure/wall-angle.md)
- [tool forces](/tooling_equipment/tool-forces.md)
- [spinning ratio](/formability_failure/spinning-ratio.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [wall thickness distribution](/quality_defects/wall-thickness-distribution.md)
- [spinning](/process_design_simulation/spinning.md)
- [cracking](/quality_defects/cracking.md)
- [wall thinning](/quality_defects/wall-thinning.md)

[^R0411]: A review of the mechanics of metal spinning (2010), p. 7, 10, 14, 16
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 7
