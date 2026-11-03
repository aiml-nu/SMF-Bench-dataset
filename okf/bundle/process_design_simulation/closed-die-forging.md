---
type: Process
title: closed-die forging
description: Closed die forging shapes heated metal inside impression dies, either flashless for near-net parts or with a flash that is trimmed afterward.
tags:
- forging
- closed die
- flashless forging
- flash forging
- impression die
- precision forging
aliases:
- close die forging
- closed die forging
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Closed die forging shapes metal in an impression die whose cavity defines the product shape. It can be flashless (precision) forging, which gives near-net shape with no flash, or flash forging, where excess material forms a flash that is later trimmed as waste [^R0317][^R0317]. The process is used for parts such as crane hooks, spanners and connecting rods [^R0403].

# Key facts

### Variants
- Flashless or precision forging shapes metal in closed dies with no flash, giving near-net shape [^R0317].
- In flash forging, excess material squeezes through a small clearance toward the end of the stroke and forms a flash, which is waste removed by trimming [^R0317].
- In flash-less forging the stock volume must equal the forged product volume exactly, with no flash allowance [^R0403].

### Advantages and limitations
- Closed-die forging has high investment in forming machines and tooling and gives little shape freedom, with one die per shape, but improves mechanical properties [^R0317][^R0317].

### Design and material control
- Closed die forging design requires a flash gap with characteristic geometry to control die filling and to avoid folds, laps and shut defects [^R0317][^R0317].
- Preform optimization and the mass distribution principle are used to reduce material loss in forging [^R0317][^R0317].

### Equipment and temperature
- A servo press can detect working load and stop the slide before bottom dead centre if loading is excessive, which benefits closed die forging [^R0482].
- Magnesium plate must be heated to 200-300 C for forming, since it is brittle at lower temperatures, and the heated plate cools quickly during transfer [^R0482].

# Practical guidance
- Design the flash gap with the characteristic geometry needed to control die filling and avoid folds, laps and shut defects [^R0317][^R0317].
- Optimize the preform and distribute mass to reduce material loss [^R0317][^R0317].
- Use a servo press able to stop before bottom dead centre when the working load is excessive [^R0482].
- Heat magnesium plate to 200-300 C before forming and account for rapid cooling during transfer [^R0482].

# Related concepts

- [flash](/quality_defects/flash.md)
- [open-die forging](/plasticity/open-die-forging.md)
- [grain flow](/quality_defects/grain-flow.md)
- [trimming](/quality_defects/trimming.md)
- [die filling](/process_design_simulation/die-filling.md)
- [magnesium alloy](/hardening_microstructure/magnesium-alloy.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 18, 32, 33, 466, 469, 470
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 114
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 14
