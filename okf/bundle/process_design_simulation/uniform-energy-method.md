---
type: Operation
title: uniform energy method
description: 'Simplest analysis method: energy balance assuming ideal frictionless homogeneous deformation, giving the ideal forming force.'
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

Simplest analysis method: energy balance assuming ideal frictionless homogeneous deformation, giving the ideal forming force.

# Key facts

- The uniform energy method is also called the ideal work method because it assumes frictionless, homogeneous deformation of the workpiece.[^R0317]
- For round billet extrusion from A0 to A1, the homogeneous deformation force equals the flow stress times the initial area times ln(A0/A1).[^R0317]

# Equations

- $F_{dh} = A_0 \bar{\sigma} \ln\frac{A_0}{A_1}$ — Ideal homogeneous deformation force in extrusion; A0 initial cross-section area, A1 final area, sigma-bar mean flow stress[^R0317]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [slab method](/process_design_simulation/slab-method.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 216, 217
