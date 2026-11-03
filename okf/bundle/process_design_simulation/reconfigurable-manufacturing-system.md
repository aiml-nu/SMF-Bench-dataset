---
type: Model
title: reconfigurable manufacturing system
description: A manufacturing system whose capacity and functionality can be changed quickly by reconfiguring machine modules, applied to sheet metal bending.
tags:
- reconfigurable manufacturing
- sheet metal bending
- modularity
- scalability
- convertibility
- flexible manufacturing
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A reconfigurable manufacturing system (RMS) is a manufacturing system designed to change its capacity and functionality quickly. It evolved from dedicated and flexible manufacturing systems to meet rapidly changing customer demand [^R0405]. In sheet metal bending, RMS uses reconfigurable bending press machines and reconfigurable assembly fixtures to suit changing part families [^R0405].

# Key facts

### Background and paradigm
- Manufacturing system paradigms evolved from dedicated manufacturing systems to flexible manufacturing systems and then to reconfigurable manufacturing systems [^R0405].
- Market demand has become rapidly changing and turbulent, requiring high quality, short product windows and adaptive production [^R0405].

### Application to bending
- RMS is applied to sheet metal bending using reconfigurable bending press machines and reconfigurable assembly fixtures [^R0405].

### Characteristics
- Scalability: reconfigurable systems can be scaled in small increments by integrating and disintegrating machine modules selected from a module library, while the number of process phases does not change during scaling [^R0405].
- Convertibility: the ability to quickly adapt system functionality to new production needs; a press brake can be converted to other operations such as shearing or drawing by adding or removing a module [^R0405].
- Diagnosability: requires a smart controller that detects faults in real time and tells managers when maintenance is needed [^R0405].
- Customization: limits system flexibility to a specific product family to achieve tailored flexibility [^R0405].

# Equations
- Scalability: $\text{Scalability}=\left(\frac{\text{Maximum production capacity}}{\text{Smallest incremental capacity}}\right)\times100\%$, where a higher value means the system can be adjusted in finer capacity steps; the source text reads this as maximum capacity over smallest incremental capacity, with values such as 100% and 66.67% [^R0405].
- Overall system convertibility: $C_s=w_1C_c+w_2C_m+w_3C_H$, where $C_c$ is configuration convertibility, $C_m$ is machine convertibility, $C_H$ is material handling convertibility, and $w_1, w_2, w_3$ are weights [^R0405].
- Machine convertibility: $C_M=\frac{\sum_{i=1}^{N}C_{M_i}}{N}$, where $C_{M_i}$ is the machine convertibility of machine $i$ and $N$ is the number of machines in the system [^R0405].

# Related concepts

- [reconfigurable bending press brake](/tooling_equipment/reconfigurable-bending-press-brake.md)
- [press brake machines](/tooling_equipment/press-brake-machines.md)
- [reconfigurable assembly fixture](/tooling_equipment/reconfigurable-assembly-fixture.md)
- [press brake](/tooling_equipment/press-brake.md)
- [modularity](/process_design_simulation/modularity.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 222, 227, 228, 229, 242, 283, 284
