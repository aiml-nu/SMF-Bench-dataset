---
type: Phenomenon
title: hall-petch effect
description: The Hall-Petch effect is the increase in yield or flow stress as grain size decreases, because grain boundaries confine dislocations.
tags:
- hall-petch
- grain size
- yield strength
- flow stress
- crystal plasticity
- dislocations
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hall-Petch effect is the increase of yield stress and flow stress with decreasing grain size. Grain boundaries confine dislocations, so smaller grains show higher yield stress while larger grains yield first at lower stress [^R0113][^R0017].

# Key facts
- Grains of different size yield at different stresses through the Hall-Petch effect, with larger grains yielding first [^R0113].
- Smaller grains confine dislocations and show higher yield stress [^R0113].
- Flow stress of ferrite increases as grain size decreases [^R0017].
- When grain sizes are mixed, the difference in yield stress produces inhomogeneous residual stresses [^R0113].

# Practical guidance
- The Hall-Petch effect must be accounted for in crystal plasticity models, either through size-dependent models or grain-size-specific calibration [^R0017].

# Related concepts

- [ferrite grain size](/hardening_microstructure/ferrite-grain-size.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [grain size effect](/hardening_microstructure/grain-size-effect.md)
- [plastic strain recovery](/hardening_microstructure/plastic-strain-recovery.md)
- [residual stress](/springback_residual/residual-stress.md)
- [reverse plastic strain](/hardening_microstructure/reverse-plastic-strain.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 42, 51
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 34, 36, 48
