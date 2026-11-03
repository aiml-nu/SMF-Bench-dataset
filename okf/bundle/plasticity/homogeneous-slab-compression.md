---
type: Process
title: homogeneous slab compression
description: Frictionless axial compression of a rectangular slab between plane-parallel dies, where lateral expansion is uniform and strains are homogeneous.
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

Frictionless axial compression of a rectangular slab between plane-parallel dies, where lateral expansion is uniform and strains are homogeneous.

# Key facts

- In frictionless slab compression the material expands laterally in x and y without interfacial friction, and the velocity field is vx = vs x/(2h), vy = vs y/(2h), vz = -vs z/h.[^R0317]
- In homogeneous slab compression all shear strain and shear strain-rate components are zero, and normal strain rates are vs/(2h) in x and y and -vs/h in z.[^R0317]
- Logarithmic strain in the compression direction equals ln(h1/h0), and the lateral strains equal ln(l1/l0) and ln(w1/w0).[^R0317]

# Equations

- $\varepsilon_z=\ln\frac{h_1}{h_0}$ — true strain in the compression direction, with h0 and h1 the initial and current slab heights[^R0317]

# Related concepts

- [velocity field](/process_design_simulation/velocity-field.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [effective strain rate](/rate_temperature/effective-strain-rate.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 99, 100
