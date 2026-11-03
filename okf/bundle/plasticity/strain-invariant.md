---
type: Model
title: strain invariant
description: Scalar combinations of strain tensor components used in constitutive modelling; I1 gives volume change and J2 gives shear magnitude.
tags: []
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

Scalar combinations of strain tensor components used in constitutive modelling; I1 gives volume change and J2 gives shear magnitude.

# Key facts

- I1 (trace of strain) represents the relative volume change for infinitesimal strains.[^R0077]
- J2 is the second invariant of the strain deviator and represents the magnitude of shear strain; it is always nonnegative.[^R0077]
- The principal strains are the roots of a cubic whose coefficients are the strain invariants I1, I2, I3.[^R0077]

# Equations

- $I_1(\varepsilon)=\mathrm{trace}(\varepsilon)=\varepsilon_{p1}+\varepsilon_{p2}+\varepsilon_{p3}$ — First strain invariant: sum of principal strains, equal to volumetric strain[^R0077]
- $J_2(\varepsilon)=\tfrac{1}{2}\,\mathrm{dev}(\varepsilon):\mathrm{dev}(\varepsilon)$ — Second deviatoric strain invariant; dev is the deviatoric part of the strain tensor[^R0077]

# Related concepts

- [engineering strain](/plasticity/engineering-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 210, 211
