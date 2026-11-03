---
type: Operation
title: solution heat treatment
description: Solution heat treatment heats an aluminium alloy to dissolve precipitates and alloying elements into the matrix, followed by quenching, which gives ductility before ageing.
tags:
- aluminium
- heat treatment
- solution treatment
- 6000 series
- temper T4
- ageing
sources:
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Solution heat treatment heats an aluminium alloy so that precipitates and alloying elements dissolve into the matrix, and then quenches it to hold them in solution. For 6000 series sheet it is performed in a continuous line, giving the T4 temper with ductility before ageing. It also drives recrystallization at final gauge.

# Key facts

### Process and temperature
- 6000 series sheet passes through a continuous solution treatment line, is heated rapidly to 500-570 C and is quenched to dissolve hardening phases [^R0413]
- The treatment holds alloying elements in solution and gives the T4 temper [^R0413]
- Recrystallization in 6000 series sheet occurs concurrently with solution treatment at final gauge [^R0413]

### Effect on microstructure and properties
- For 6xxx alloys, ductility comes from solution heat treatment (T4 condition) and strength comes from ageing (T6 condition) [^R0435]
- Solution treatment dissolves low melting point Mg2Si and Si particles, which otherwise harden the matrix during deformation [^R0435]
- Solution treatment transforms beta AlFeSi particles into alpha AlFeMnSi, which improves formability [^R0435]
- Precipitates that persist before full solutionizing pin grain boundaries and inhibit grain growth during recrystallization [^R0413]

### Example parameters
- The recommended T6 heat treatment for AA6082 is solution treating at 525 C for 30 min followed by ageing at 190 C for 9 h [^R0435]

# Practical guidance
- For AA6082 T6, solution treat at 525 C for 30 min and then age at 190 C for 9 h [^R0435]

# Related concepts

- [precipitation hardening](/hardening_microstructure/precipitation-hardening.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [ductility](/formability_failure/ductility.md)

[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 3, 9, 10
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 2, 4
