---
type: Process
title: open-die forging
description: Open die forging compresses a workpiece between flat or simple dies that do not enclose it, letting metal flow freely sideways, as in upsetting a billet or cogging large ingots.
tags:
- forging
- open die
- upsetting
- cogging
- deformation
- friction
aliases:
- open die forging
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Open die forging is a process in which a workpiece is compressed between flat platens or simple dies that do not enclose it, so metal can flow sideways without restriction [^R0325][^R0403]. The simplest case is upsetting a billet, and large simple shapes are often produced this way [^R0325]. Large cast ingots are forged stepwise with lateral movement between blows, a practice called cogging [^R0317].

# Key facts

### Deformation behaviour
- Metal flows without sideways restriction between flat platens [^R0325].
- Without friction, deformation is homogeneous and diameter increases uniformly with height reduction [^R0325].
- Friction at the die-billet interface causes barreling, and the effect grows as the diameter-to-height ratio increases [^R0325].
- In open die forging a cylindrical work is compressed between two flat dies, reducing its height and increasing its cross-sectional area [^R0403].

### Geometry and accuracy
- The surface is shaped without die contact, so open-die forgings lack accurate final geometry [^R0317].
- Open-die forgings are therefore forged oversize and then machined [^R0317].

### Typical products
- Open-die forged products include rings, pressure vessels and gas-turbine shafts [^R0403].

# Equations
- True strain in ideal upsetting: $\varepsilon = \ln\left(\frac{h_0}{h}\right)$, where $\varepsilon$ is true strain, $h_0$ is initial height and $h$ is current height [^R0325].
- True strain during open-die forging: $\varepsilon = \ln\frac{h_o}{h}$, where $h_o$ is pre-forging height and $h$ is instantaneous or final height [^R0403].
- Forging force: $F = \sigma_f A$, where $F$ is forging force, $\sigma_f$ is flow stress at the current strain and $A$ is cross-sectional area [^R0325].
- Forging force including friction and shape effects: $F = K_f \sigma_f A$, where $K_f$ is the forging shape factor [^R0325].

# Practical guidance
- Forge open-die parts oversize and machine them to final geometry, since the process does not give accurate final shape [^R0317].

# Related concepts

- [closed-die forging](/process_design_simulation/closed-die-forging.md)
- [machining](/quality_defects/machining.md)
- [barreling](/quality_defects/barreling.md)
- [flow stress](/plasticity/flow-stress.md)
- [forging shape factor](/plasticity/forging-shape-factor.md)
- [friction](/tribology/friction.md)
- [forging force](/plasticity/forging-force.md)
- [true strain](/plasticity/true-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 31, 32
[^R0325]: Metal forming processes (lecture slides) (), p. 6, 8, 9
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 114, 115, 116
