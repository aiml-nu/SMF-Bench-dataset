---
type: Economics
title: electric energy consumption in single point incremental forming
description: Electric energy consumption in single point incremental forming (SPIF) is driven mainly by forming time and machine efficiency, with non-dedicated machines performing poorly.
tags:
- spif
- energy consumption
- incremental forming
- forming time
- machine efficiency
- sustainability
sources:
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Electric energy consumption in single point incremental forming depends strongly on how long the forming process takes and how efficiently the machine converts power into tool displacement. Forming time is the dominant share of energy demand. Non-dedicated machines such as CNC mills show very low efficiency for this process.

# Key facts

### Dominant contributors
- Electric energy during forming time is the dominant share of SPIF energy demand [^R0497]
- Only about 16 to 22 percent of total electric energy in one study was used for tool displacement and forming; the rest was idle running of controllers and power supplies [^R0497]

### Machine comparisons
- A CNC milling machine used for SPIF had a forming time of 430 s and average power of 2825 W, while a six-axis robot needed 287 s at 181 W [^R0497]
- Forming time dropped from 420 s on a CNC mill to 12 s in high speed incremental forming on a CNC lathe, cutting energy from 1333.0 kJ to 103.6 kJ [^R0497]

### Environmental context
- Incremental forming is environmentally advantageous over conventional stamping for small batches, reported up to about 300 parts [^R0497]

# Practical guidance
- Reduce forming time first, through toolpath optimisation and use of the highest admissible feed rate, as the primary strategy to cut energy [^R0497]

# Equations
- $E = \int P\,dt$, where $E$ is electric energy, $P$ is machine power and $t$ is time; reducing $t$ (forming time) lowers $E$ for a given average power [^R0497]

# Related concepts

- [forming time](/rate_temperature/forming-time.md)
- [feed rate](/process_design_simulation/feed-rate.md)
- [high speed incremental forming](/economics_sustainability/high-speed-incremental-forming.md)

[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 23, 24, 25
