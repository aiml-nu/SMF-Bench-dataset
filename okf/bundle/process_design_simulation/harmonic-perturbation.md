---
type: Model
title: harmonic perturbation
description: Harmonic perturbation is the mechanism that separates linear harmonic loads from prestress loads so each is applied only in the appropriate study type.
tags:
- harmonic perturbation
- frequency response
- perturbation study
- prescribed displacement
- linear perturbation
- load selection
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Harmonic perturbation is a load and prescribed-displacement setting that separates linear harmonic loads from prestress loads. A load marked Harmonic Perturbation is applied only in perturbation-type studies, and loads without this selection are ignored there. For frequency response of a perturbation study, the harmonic part of non-zero prescribed displacements is specified through a harmonic perturbation subnode.

# Key facts

### Load application
- A load marked Harmonic Perturbation is applied only in a perturbation-type study; loads without this selection are ignored in such studies [^R0077]
- With default settings, a Frequency Domain study and a Frequency-Domain Modal study cannot use the same load set, because only the modal study responds to perturbation loads [^R0077]

### Linearity and nonlinearity
- Setting Linearity to Linear perturbation in a frequency domain stationary solver includes geometric nonlinearity through a split between material and spatial frames, allowing follower load stiffness and contact linearization [^R0077]

### Harmonic prescribed displacements
- The harmonic perturbation subnode is used when the study step is a frequency response of perturbation type [^R0077]
- Only degrees of freedom prescribed in the parent node can be assigned a harmonic value [^R0077]

# Practical guidance
- Mark loads intended for perturbation studies with Harmonic Perturbation; unmarked loads are ignored in those studies [^R0077]
- Use separate load sets for a Frequency Domain study and a Frequency-Domain Modal study under default settings, since only the modal study responds to perturbation loads [^R0077]
- Assign harmonic values only to degrees of freedom already prescribed in the parent node [^R0077]

# Related concepts

- [frequency domain analysis](/process_design_simulation/frequency-domain-analysis.md)
- [prestressed analysis](/process_design_simulation/prestressed-analysis.md)
- [harmonic load phase](/rate_temperature/harmonic-load-phase.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 46, 47, 669
