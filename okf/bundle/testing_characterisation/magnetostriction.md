---
type: Phenomenon
title: magnetostriction
description: Magnetostriction is the coupling between a magnetic material's magnetisation and its mechanical strain, covering the direct (Joule) and inverse (Villari) effects.
tags:
- magnetostriction
- magnetoelastic
- joule effect
- villari effect
- magnetic residual stress
- domains
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Magnetostriction is the two-way coupling between magnetisation and mechanical deformation in magnetic materials, arising from magnetoelastic coupling. Its direct form, the Joule effect, is deformation caused by magnetisation, and its inverse form, the Villari effect, is a change of magnetisation caused by stress or strain [^R0077][^R0309]. The effect is traced to spin-orbit coupling at the atomic level, and all magnetic materials show it to some degree [^R0077].

# Key facts

### Coupling and effects
- Magnetoelastic coupling, which all magnetic materials exhibit to some degree, originates from spin-orbit coupling at the atomic level [^R0077].
- The Joule effect is deformation caused by magnetisation in an applied magnetic field [^R0077].
- The Villari effect is the change in magnetisation caused by applied mechanical stress or strain [^R0077].
- The Villari effect is mainly used in sensors, while the Joule effect is used in transducers [^R0077].
- Magnetostrictive strain of domains along their magnetisation direction depends on stress, and this underpins magnetic residual stress measurement [^R0313].

### Domain behaviour under stress
- Under stress, domains most nearly oriented to tensile stress grow in positive magnetostriction and shrink in negative magnetostriction [^R0309].
- A stress change alters the number of domains aligned along the magnetic easy axes, making ferromagnetic steels sensitive to internal stress [^R0313].

### Interference from other variables
- Hardness, texture and grain size also affect magnetic measurements, so combined magnetic techniques are needed to remove their influence [^R0313].

### Modelling notes
- The default coupling in the modelling software is fully coupled, including both direct and inverse effects [^R0077].
- The Lorentz force contribution is available only in 2D and 2D axisymmetric geometries and has no effect in stationary studies [^R0077].
- Terfenol-D under 100 kA/m bias and 30 MPa prestress is given as a magnetostrictive example [^R0077].

# Equations
No equations are given in the source notes.

# Practical guidance
- Combined magnetic techniques are needed to remove the influence of hardness, texture and grain size on magnetic measurements [^R0313].

# Related concepts

- [lorentz force](/plasticity/lorentz-force.md)
- [barkhausen noise](/testing_characterisation/barkhausen-noise.md)
- [magnetic method](/testing_characterisation/magnetic-method.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 341, 343, 855
[^R0309]: Analysis of residual stresses (2012), p. 6
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 33, 34
