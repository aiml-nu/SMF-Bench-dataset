---
type: Property
title: displacement rate
description: Absolute tip displacement per unit time used to control microcompression; chosen to resolve discrete dislocation displacement rather than relative strain rate.
tags: []
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Absolute tip displacement per unit time used to control microcompression; chosen to resolve discrete dislocation displacement rather than relative strain rate.

# Key facts

- Microcompression is controlled by absolute displacement rate rather than strain rate, because intermittent events are described by absolute dislocation displacement.[^R0011]
- Drift rates of 0.05 nm/s are the default acceptable thermal/instrument drift for the devices.[^R0011]
- For a 250 s acquisition at 0.6 nm/s the total displacement is 150 nm.[^R0011]

# Equations

- $\dot{\varepsilon}=\frac{\dot{d}}{h}$ — Strain rate equals absolute displacement rate divided by sample height h; e.g. 0.6 nm/s on 6000 nm gives 1e-4 1/s.[^R0011]

# Related concepts

- [microcompression](/testing_characterisation/microcompression.md)
- [dislocation avalanche](/plasticity/dislocation-avalanche.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 31, 32
