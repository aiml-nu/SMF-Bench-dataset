---
type: Property
title: feed rate
description: Feed rate is the speed at which a tool or roller advances along its path, and it governs forming time, energy, formability, stresses and surface quality across machining and incremental and spinning forming processes.
tags:
- feed rate
- forming time
- formability
- surface finish
- spinning
- spif
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Feed rate is the speed at which a tool or roller travels along its path or axis. In milling it is the distance the cutter advances per minute, calculated from spindle speed, number of flutes and feed per tooth. In sheet metal and tube forming it sets the tool or roller speed, which affects forming time, energy, stresses and surface quality.

# Key facts

### Time and energy
- A higher feed rate speeds up the forming process and reduces the energy requirement through shorter forming time [^R0405]
- Working at the highest admissible feed rate reduces SPIF energy demand [^R0497]

### Formability and force
- Feed rate has little to no effect on formability and forming force [^R0405]
- A decrease in feed rate improves formability and surface finish, with a moderate feed rate being preferred [^R0405]
- Increasing feed rate reduced time to failure for all but 3 of the 12 model pairs [^R0387]

### Stresses and wrinkling
- Feed rate increases stresses during deformation but did not measurably change bending moments in the blank between passes [^R0387]
- Higher feed rates accelerate wrinkling by raising in-material stresses [^R0487]

### Surface finish and accuracy
- A slower feed rate generally gives a smoother finish because the cutter takes smaller bites [^R0328]
- Too high a feed rate causes non-uniform thickness, diameter reduction, rough surface and thread-like serrations; too low a feed rate makes material flow radially and increases the blank inner diameter [^R0487]
- Increasing feed rate increases spinning force, thickness strain and surface roughness, and decreases diametral accuracy in aluminium tube flow forming (Yao and Murata) [^R0487]

# Equations
- $IPM = RPM \times N \times F$, where $IPM$ is feed rate in inches per minute, $RPM$ is spindle speed, $N$ is number of teeth or flutes, and $F$ is feed per tooth in inches [^R0328]
- Example from the source: with 1,909 rpm, 4 flutes and 0.003 inch per tooth, the feed is about 22.9 inches per minute [^R0328]

# Practical guidance
- Use the highest admissible feed rate in SPIF to reduce energy demand [^R0497]
- A moderate feed rate is preferred for formability and surface finish [^R0405]
- In flow forming, a compromise with blank thickness and roller profile is needed for flow and surface finish [^R0487]

# Related concepts

- [forming time](/rate_temperature/forming-time.md)
- [spindle speed calculation](/tooling_equipment/spindle-speed-calculation.md)
- [surface feet per minute](/tooling_equipment/surface-feet-per-minute.md)
- [wrinkling failure](/formability_failure/wrinkling-failure.md)
- [roller feed per pass](/process_design_simulation/roller-feed-per-pass.md)
- [energy consumption](/economics_sustainability/energy-consumption.md)
- [formability](/formability_failure/formability.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [flow forming](/plasticity/flow-forming.md)
- [attack angle](/process_design_simulation/attack-angle.md)
- [spinnability](/formability_failure/spinnability.md)
- [electric energy consumption in single point incremental forming](/economics_sustainability/electric-energy-consumption-in-single-point-incremental-forming.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 188, 189
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 15
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 67, 69, 71, 137
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 15, 16
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 24, 25
