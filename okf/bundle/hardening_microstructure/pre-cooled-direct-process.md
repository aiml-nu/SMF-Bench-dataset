---
type: Process
title: pre-cooled direct process
description: A direct hot stamping variant that inserts a pre-cooling step before forming, enabling galvannealed coatings and deeper drawing.
tags:
- hot stamping
- pre-cooling
- galvannealed
- 22MnB5
- 20MnB8
- liquid metal embrittlement
sources:
- id: R0441
  resource: /references/R0441.md
  title: PHS Production Methods (AHSS Guidelines / AHSS Insights)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The pre cooled direct process is a direct hot stamping variant in which heated blanks are cooled to a lower forming temperature before forming. Pre-cooling is used to avoid liquid zinc during forming of galvannealed coatings and to reduce microcrack depth. It may also allow deeper drawing and better thickness distribution.[^R0441]

# Key facts

### Coating and embrittlement
- Galvannealed coatings solidify between 530 °C and 782 °C depending on zinc content.[^R0441]
- Liquid metal embrittlement is avoided if forming occurs without liquid zinc present.[^R0441]
- Forming at lower temperature significantly reduces microcrack depth in galvannealed 22MnB5 blanks heated to 900 °C.[^R0441]

### Process temperatures and times
- Blanks are heated above about 870-900 °C and soaked at least 45 seconds, then pre-cooled to about 500 °C before forming.[^R0441]
- Pre-cooling should proceed above 20 °C/s, transfer to press should take under 7 seconds, and cooling after pre-cooling should be over 40 °C/s.[^R0441]

### Grade-specific behaviour
- The 20MnB8 grade (0.20% C, about 2% Mn) has a critical cooling rate near 10 °C/s, which slows transformation so the blank can be transferred from pre-cooling to the die.[^R0441]

### Forming benefits
- Pre-cooling may allow drawing deeper parts or better thickness distribution.[^R0441]

# Practical guidance
- Pre-cool blanks to about 500 °C, at a rate above 20 °C/s, before forming.[^R0441]
- Keep transfer from pre-cooling to press under 7 seconds.[^R0441]
- Cool at over 40 °C/s after pre-cooling.[^R0441]

# Related concepts

- [liquid metal embrittlement](/quality_defects/liquid-metal-embrittlement.md)
- [galvannealed coating](/tribology/galvannealed-coating.md)
- [critical cooling rate](/hardening_microstructure/critical-cooling-rate.md)
- [direct hot stamping](/process_design_simulation/direct-hot-stamping.md)

[^R0441]: PHS Production Methods (AHSS Guidelines / AHSS Insights) (), p. 4, 5
