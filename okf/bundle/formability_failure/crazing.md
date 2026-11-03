---
type: Phenomenon
title: crazing
description: Crazing is a localised failure mode in amorphous polymers in which microvoids and fibrils form at stress concentrations and coalesce into crazes that lead to brittle failure.
tags:
- crazing
- amorphous polymers
- voids
- fracture
- phase field
- damage
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Crazing is a localised failure mode in amorphous polymers in which voids at stress concentrations grow and coalesce into crazes. Crazes contain microvoids and fibrils and lead to brittle failure under tension-dominated loading. It is a deformation mode under volumetric (tensile) loading that forms macroscopic porosity.

# Key facts

### Mechanism
- Crazing develops macroscopic porosity and occurs at stress concentrations produced by voids or surface grooves [^R0113]
- Voids grow and coalesce into crazes that lead to failure, even if voids were not initially present [^R0113]
- Crazes contain microvoids and fibrils [^R0113]
- Stress concentrations from defects cause local stress concentrations that break the pressure modified von Mises relation during crazing [^R0113]
- In phase field simulations the craze grows perpendicular to the maximum principal stress [^R0113]

### Loading and modelling
- Tension-dominated biaxial loading causes crazing and brittle failure [^R0113]
- A phase field damage model with explicit voids can explain the breakdown of the pressure modified von Mises relation during crazing [^R0113]
- Below about 10 MPa volumetric stress, the deviatoric-volumetric relation stays linear with a larger slope when a void is present; above 10 MPa the yield surface trends match experiments [^R0113]

# Practical guidance
- Avoid surface grooves and voids at stress concentrations, since these sites initiate crazing [^R0113]

# Related concepts

- [pressure-modified von Mises criterion](/formability_failure/pressure-modified-von-mises-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [amorphous polymer](/formability_failure/amorphous-polymer.md)
- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [shear yielding](/formability_failure/shear-yielding.md)
- [stress concentration](/formability_failure/stress-concentration.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 17, 76, 95, 97, 98
