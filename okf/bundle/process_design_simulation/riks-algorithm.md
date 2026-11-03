---
type: Operation
title: Riks algorithm
description: ABAQUS arc-length solver used to keep stress triaxiality constant under displacement control when simultaneous axial and transverse loads cause instability.
tags: []
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

ABAQUS arc-length solver used to keep stress triaxiality constant under displacement control when simultaneous axial and transverse loads cause instability.

# Key facts

- The Riks algorithm is used to apply incremental loads under displacement control, avoiding convergence problems from unstable load-displacement response at large displacements.[^R0017]
- With the dload option, axial and transverse stresses applied with Riks gave consistent triaxiality; very low load magnitudes failed to converge.[^R0017]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 33, 37, 38, 77
