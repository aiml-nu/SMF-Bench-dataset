---
type: Equipment
title: pre-tensioned bolt
description: Bolted joint modeled with a prescribed pre-stress via a slit boundary in the bolt shank, using a multi-step study so the pre-stress is independent of surrounding flexibility.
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

Bolted joint modeled with a prescribed pre-stress via a slit boundary in the bolt shank, using a multi-step study so the pre-stress is independent of surrounding flexibility.

# Key facts

- Bolts must be modeled with 3D solid elements and need at least one internal boundary perpendicular to the bolt axis in the shank (slit boundary).[^R0077]
- A direct load on the bolt, such as an initial stress, gives less than the intended stress because the surrounding material compresses; a separate pre-tension study step is needed.[^R0077]
- In a symmetry-plane model with automatic symmetry detection, the prescribed pre-tension force is interpreted as the force in the whole bolt.[^R0077]
- Each bolt has a single predeformation degree of freedom whose reaction force gives the axial bolt force; service-load steps must keep the pre-tension degrees of freedom fixed.[^R0077]

# Equations

- $[\![u]\!]=u_u-u_d=d\,n$ — Displacement jump across the slit boundary, with u_u and u_d the upper and lower side displacements, d the predeformation and n the normal pointing out from the lower side[^R0077]

# Related concepts

- [stress linearization](/testing_characterisation/stress-linearization.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 178, 179, 180, 181, 182
