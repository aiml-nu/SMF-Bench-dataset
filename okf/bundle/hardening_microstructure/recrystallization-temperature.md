---
type: Property
title: recrystallization temperature
description: The temperature above which deformed grains are replaced by new strain-free grains, used to separate cold, warm and hot working.
tags:
- recrystallization
- annealing
- hot working
- cold working
- melting temperature
- grain size
sources:
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The recrystallization temperature is the temperature above which deformed grains recrystallize into new strain-free grains. It is used to separate cold, warm and hot working. It is defined as the minimum temperature at which complete recrystallization of a cold-worked metal occurs within a specified time. [^R0403][^R0133][^R0415]

# Key facts

### Dependence on processing and composition
- The recrystallization temperature is not constant; it depends on the amount of cold work and the annealing time. [^R0403]
- Increasing cold work reduces the recrystallization temperature; grain size and composition also affect it. [^R0415]
- For cold-worked nickel alloys, the temperature falls with more cold work and depends on grain size and composition. [^R0415]

### Typical values
- Aluminium recrystallizes at about 100 C and copper at about 270 C. [^R0403]
- Copper (melting point 1085 C) has a recrystallization temperature near 270 C. [^R0403]
- Tin has a recrystallization temperature of about -71 C, so tin is hot worked at ambient temperature. [^R0403]

### Relation to melting temperature and working regimes
- Hot working starts above the recrystallization temperature, taken as about 0.5 Tm. [^R0133]
- The notes give a different estimate: the recrystallization temperature is approximately 0.4 times the melting temperature in K, though it depends on % cold work and annealing time. These two estimates (0.4 Tm and 0.5 Tm) are given in different sources and are not reconciled in the notes. [^R0403][^R0133]

### High-temperature service
- Alloys for high-temperature service above 595 C are often used in the grain-coarsened condition. [^R0415]

# Equations
- $T_r \approx 0.4\,T_m$, where $T_r$ is the recrystallization temperature (K) and $T_m$ is the melting temperature (K). [^R0403]

# Practical guidance
- Tin, with a recrystallization temperature near -71 C, can be hot worked at ambient temperature. [^R0403]

# Related concepts

- [cold working](/hardening_microstructure/cold-working.md)
- [hot working](/hardening_microstructure/hot-working.md)
- [warm working](/rate_temperature/warm-working.md)
- [recrystallization annealing](/hardening_microstructure/recrystallization-annealing.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [creep](/rate_temperature/creep.md)

[^R0133]: Fundamentals of Metal Forming (), p. 21
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 58, 59, 76, 77, 79
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 2
