---
type: Model
title: dislocation motion velocity model
description: Dislocation dynamics view that plastic shear rate is set by mobile dislocation density times mean velocity, with velocity depending on local force, and thermally activated breakaway from obstacles controlling real rates.
tags: []
sources:
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Dislocation dynamics view that plastic shear rate is set by mobile dislocation density times mean velocity, with velocity depending on local force, and thermally activated breakaway from obstacles controlling real rates.

# Key facts

- The permanent shear rate equals the Burgers vector times the mobile dislocation density times the mean dislocation velocity, so the shear rate on a system depends on stress through the mean velocity.[^R0281]
- In structural metals with many slip obstacles, dislocation motion is better modeled as a series of unstable jumps between obstacles, with thermally assisted breakaway controlling the rate, and the waiting time is a random function of force.[^R0281]
- Generating a hundred dislocation loops of 50 micron radius produces plastic strain on the order of 10^-10 in a cubic centimeter specimen, so local dislocation changes have negligible macroscopic effect.[^R0281]

# Equations

- $\dot{\gamma}=b\,\rho\,\bar{v}$ — Permanent shear strain rate on a slip system; b is Burgers vector magnitude, rho the mobile dislocation density, and v-bar the mean dislocation velocity.[^R0281]

# Related concepts

- [slip displacement](/plasticity/slip-displacement.md)
- [acoustic emission](/testing_characterisation/acoustic-emission.md)

[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 5, 6
