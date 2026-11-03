---
type: Phenomenon
title: friction in forging
description: Interface friction between tool and workpiece raises forging force and energy needs and affects quality; it is not repeatable and the coefficient is not constant in practice.
tags: []
sources:
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Interface friction between tool and workpiece raises forging force and energy needs and affects quality; it is not repeatable and the coefficient is not constant in practice.

# Key facts

- Friction increases energy requirements and affects lubrication and quality in forming.[^R0485]
- Friction is not repeatable and the friction coefficient is not constant in practice.[^R0485]
- Friction at the die-workpiece interface makes the forming pressure rise toward the center of an axisymmetric upset, which is modeled with an exponential decay in radial stress.[^R0485]

# Equations

- $\sigma_z = -Y \cdot e^{\frac{2\mu}{h}(R-r)}$ — Axial stress in axisymmetric upsetting; Y is the yield stress in shear (Tresca), mu the friction coefficient, h the sample height, R the outer radius and r the radial position[^R0485]
- $\frac{d\sigma_r}{r} = \frac{2\mu P}{h} = -\frac{2\mu\sigma_z}{h}$ — Radial equilibrium in upsetting: change of radial stress per radius, where P is contact pressure and sigma_z the axial stress[^R0485]

# Related concepts

- [forging force](/plasticity/forging-force.md)
- [lubrication](/tribology/lubrication.md)
- [plastic deformation](/plasticity/plastic-deformation.md)

[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 8, 11, 12
