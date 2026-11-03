---
type: Phenomenon
title: hardening
description: Hardening describes how the yield surface and flow stress of a sheet metal evolve with plastic deformation, under isotropic, kinematic, rotational, frictional or combined rules.
tags:
- hardening
- yield surface
- flow stress
- kinematic hardening
- isotropic hardening
- wrinkling
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hardening describes how the yield surface and flow stress change as plastic deformation accumulates. The yield surface may expand (isotropic), translate (kinematic), rotate or shift in frictional forms. Hardening rule choice affects predictions, including wrinkling.

# Key facts
- A unified level-set model can predict isotropic, kinematic, rotational and frictional hardening or softening for pressure-dependent materials [^R0016].
- A neural-network yield function can capture complex yield surface evolution as a function of accumulated plastic strain [^R0016].
- Three hardening rules (isotropic, kinematic and combined) were compared with von Mises [^R0385].
- Kinematic hardening with von Mises gave unreasonable wrinkling predictions, indicating that hardening rule choice matters for wrinkling [^R0385].

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [accumulated plastic strain](/hardening_microstructure/accumulated-plastic-strain.md)
- [constitutive model](/plasticity/constitutive-model.md)
- [side-wall wrinkling](/quality_defects/wall-wrinkling.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 9, 11
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 9, 10, 11
