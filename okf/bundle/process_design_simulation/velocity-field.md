---
type: Model
title: velocity field
description: A description of material velocity components as functions of position; strains and strain rates follow from its spatial derivatives.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A description of material velocity components as functions of position; strains and strain rates follow from its spatial derivatives.

# Key facts

- A proposed velocity field is valid only if it satisfies volume constancy everywhere in the deforming body and the boundary conditions of the real process.[^R0317]
- Once the velocity components and their time variation are known, displacements, strains and strain rates can be deduced from them.[^R0317]
- Stationary forming processes such as wire drawing, rolling and lubricated conical die extrusion have a time-independent velocity field after start-up, while forging is nonstationary.[^R0317]
- Strain rate components follow as spatial derivatives of the particle velocity components.[^R0317]

# Equations

- $\dot\varepsilon_x=\frac{\partial v_x}{\partial x},\quad \dot\varepsilon_{xy}=\frac12\left(\frac{\partial v_x}{\partial y}+\frac{\partial v_y}{\partial x}\right)$ — Normal and shear strain rate from velocity components v_x, v_y (x,y directions)[^R0317]

# Related concepts

- [homogeneous slab compression](/plasticity/homogeneous-slab-compression.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 96, 98, 99
