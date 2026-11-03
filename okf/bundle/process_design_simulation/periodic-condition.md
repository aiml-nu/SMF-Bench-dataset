---
type: Practice
title: periodic condition
description: A boundary condition that relates displacements (and rotations) on source and destination edge sets of the same shape for periodic, antiperiodic, Floquet, or cyclic structures.
tags:
- periodic condition
- boundary condition
- floquet periodicity
- cyclic symmetry
- antiperiodicity
- unit cell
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
A periodic condition relates the displacements on a source boundary set to those on a destination boundary set of the same shape. It is used for periodic structures, cyclic sectors, and Floquet-type excitation. The condition can also relate rotations on the edge sets. [^R0077]

# Key facts

### Types of periodic condition
- Available types are continuity, antiperiodicity, user defined, Floquet periodicity for frequency domain unit cells, and cyclic symmetry for sector-based structures such as fans. [^R0077]
- For continuity, destination displacements equal source displacements; for antiperiodicity, they equal the negative of the source displacements. [^R0077]
- Floquet periodicity uses a wave number vector for the excitation and applies to frequency domain problems. [^R0077]
- For cyclic symmetry, the azimuthal mode number ranges from 0 to N/2, where N is the number of sectors in a full revolution. [^R0077]

### Mesh and coordinate requirements
- Source and destination meshes need not match, but local accuracy is better when they do. [^R0077]
- For shells, the periodic condition acts on edges, so orientation coordinate systems for the source and destination must be provided. The global coordinate system works only when the edges are parallel. [^R0077]

# Equations
- Continuity: $u_{d} = u_{s}$, where $u_{d}$ is the destination displacement and $u_{s}$ is the source displacement. [^R0077]
- Antiperiodicity: $u_{d} = -u_{s}$, where $u_{d}$ and $u_{s}$ are as above. [^R0077]
- Cyclic symmetry mode number range: $0 \le n \le N/2$, where $n$ is the azimuthal mode number and $N$ is the number of sectors in a full revolution. [^R0077]

# Practical guidance
- Match source and destination meshes where possible to improve local accuracy. [^R0077]
- For shell structures, define orientation coordinate systems for source and destination edges; use the global system only when the edges are parallel. [^R0077]

# Related concepts

- [prescribed displacement](/process_design_simulation/prescribed-displacement.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 545, 546, 654, 655, 656
