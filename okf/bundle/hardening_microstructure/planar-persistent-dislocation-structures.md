---
type: Phenomenon
title: planar persistent dislocation structures
description: Planar persistent dislocation structures are dislocation arrangements whose evolution during non-monotonic loading governs transient hardening in the Teodosiu-Hu model.
tags:
- dislocations
- transient hardening
- teodosiu-hu model
- strain-path change
- isotropic hardening
- persistent dislocation structures
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Planar persistent dislocation structures (PPDS) are persistent dislocation arrangements whose evolution governs transient hardening in the Teodosiu-Hu model. Their evolution during non-monotonic loading is considered the physical origin of transient hardening phenomena. In the Teodosiu-Hu model they contribute to isotropic hardening and produce strain-path change effects.

# Key facts

### Contribution to hardening
- In the Teodosiu-Hu model, the PPDS contribution to isotropic hardening is proportional to the norm of the directional PPDS tensor, with a material parameter [^R0294]
- PPDS evolution is considered the physical origin of transient hardening phenomena [^R0288]

### Active and latent parts
- The strength of PPDS is split into an active-slip part and a latent part [^R0288]
- The PPDS associated with the currently active slip direction evolve differently from the latent PPDS during strain-path change [^R0294]

# Equations
- Isotropic hardening contribution of PPDS: proportional to $\|\mathbf{P}\|$, where $\mathbf{P}$ is the directional PPDS tensor and $\|\cdot\|$ its norm; the proportionality constant is a material parameter [^R0294]

# Practical guidance
- Not specified in the notes.

# Related concepts

- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [teodosiu-hu microstructure-based hardening](/hardening_microstructure/teodosiu-hu-microstructure-based-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 9
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 5
