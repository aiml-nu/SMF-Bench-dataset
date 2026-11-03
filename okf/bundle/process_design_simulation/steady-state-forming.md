---
type: Model
title: steady-state forming
description: Idealisation in which all field variables at a fixed spatial point are independent of time, though material points follow fixed trajectories; used to model continuous forming such as rolling and extrusion.
tags: []
sources:
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Idealisation in which all field variables at a fixed spatial point are independent of time, though material points follow fixed trajectories; used to model continuous forming such as rolling and extrusion.

# Key facts

- Steady-state flow exists in a domain when, at every spatial point, all variables needed to describe the problem are independent of time, even though material points move along fixed trajectories.[^R0580]
- The steady-state assumption is a rather accurate approximation when the deforming zone is shorter than about half the rigid parts before or after it, so end effects become negligible.[^R0580]
- In sheet rolling the deformed zone is a few centimetres long while the rolled sheet is several hundred metres, so steady state is accurate; in extrusion the billet is only about ten diameters long so the steady-state part is a smaller fraction of the process.[^R0580]
- Steady-state formulations are generally available for purely viscoplastic materials, whereas elastoplastic models are hard to handle in Eulerian form and are usually solved incrementally.[^R0580]

# Related concepts

- [slab method](/process_design_simulation/slab-method.md)
- [rolling](/process_design_simulation/rolling.md)
- [extrusion](/process_design_simulation/extrusion.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)

[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 2
