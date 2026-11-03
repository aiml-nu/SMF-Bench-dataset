---
type: Phenomenon
title: thermal residual stress
description: Residual stress arising from temperature gradients during rapid cooling such as quenching, with a tensile exterior and compressive interior.
tags:
- residual stress
- quenching
- thermal gradient
- glass toughening
- aluminium alloys
- thermal misfit
sources:
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thermal residual stress is stress left in a body by temperature gradients, most notably during rapid cooling such as quenching. The faster-cooling exterior contracts more than the warmer interior, so the exterior ends in tension and the interior in compression. [^R0311][^R0304]

# Key facts

### Origin and persistence
- During rapid cooling the exterior contracts more than the warmer interior, giving tensile stress at the surface and compressive stress inside. [^R0311][^R0304]
- These stresses are transient unless the gradients are severe or the interior yield stress is low enough to cause permanent plastic deformation, in which case permanent residual stress remains. [^R0311][^R0304]

### Glass
- Quenching (thermal toughening) of glass from above the glass transition temperature introduces compressive in-plane surface stresses. [^R0311][^R0304]
- The stored elastic energy controls fragment size in a mosaic crack pattern on failure. [^R0311]
- Typical values reported: fragment size about 10 mm, mid-plane tensile stress around 50 MPa, and fracture energy about 10 J per square metre. [^R0311]

### Aluminium alloys
- Quenching of age-hardenable Al alloys introduces such residual stresses. [^R0311]
- These stresses can cause distortion during machining of billets and are a serious problem in aerospace. [^R0311]

### Two-phase and non-cubic materials
- Two-phase materials and non-cubic crystals develop intergranular thermal misfit stresses on heating or cooling, even when cooling is uniform. [^R0311]
- Combined with preferred grain orientation, these misfit stresses can cause distortion under thermal cycling. [^R0311]

# Equations
No equations are given in the source notes.

# Practical guidance
- Quenching of age-hardenable Al alloys should account for the residual stresses it introduces, since they can distort billets during machining. [^R0311]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 6
[^R0311]: Residual stress and its role in failure (2007), p. 18, 19, 20
