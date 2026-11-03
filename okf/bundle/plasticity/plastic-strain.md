---
type: Phenomenon
title: plastic strain
description: Permanent inelastic strain that remains after unloading and governs springback behaviour and dimensional defects in formed sheet parts.
tags:
- plastic strain
- springback
- elastic strain
- total strain
- forming
- sheet metal
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0093
  resource: /references/R0093.md
  title: Springback compensation of symmetrical and quasi-symmetrical sheet metal car body parts
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
- id: R0377
  resource: /references/R0377.md
  title: Strain Hardening (Plasticity course notes)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic strain is the permanent, inelastic part of the total strain that remains after a sheet metal part is unloaded. It is removed from the total strain to obtain the elastic strain, and total natural strain is the sum of elastic and plastic strain [^R0377][^R0077]. Its magnitude and distribution across the part control unstable springback and dimensional defects such as end flare [^R0093][^R0352].

# Key facts

### Definition and relation to other strains
- Plastic strain is the permanent inelastic strain remaining after unloading and is subtracted from total strain to obtain elastic strain [^R0077].
- Total strain is the sum of elastic strain and plastic strain [^R0377].
- Transverse plastic strains are half the axial plastic strain [^R0377].

### Role in springback
- Regions that remain only elastically deformed were assumed to contribute to unstable springback of a car roof and battery cover in the reference simulation [^R0093].
- Increasing blank holder force on the car roof plastically stretched all areas and changed springback from twisting to a quasi-symmetrical, stable bending state [^R0093].

### Plasticisation limits
- On the battery cover, increasing blank holder force to plasticise all areas caused predicted cracking according to the forming limit curve, before full plasticisation was reached [^R0093].

### Distribution and station layout
- A 4-station layout showed steep plastic strain gradients and pronounced localized peaks at leading and trailing edges, due to high bending applied over a short forming length [^R0352].
- A 6-station layout gave progressive, even plastic strain development with lower peak values and gentler gradients, leading to more stable dimensions [^R0352].

# Equations
- Total natural strain: $\varepsilon = \varepsilon^e + \varepsilon^p$, where $\varepsilon$ is total natural strain, $\varepsilon^e$ elastic strain and $\varepsilon^p$ plastic strain [^R0377].
- Elastic strain: $\varepsilon^e = \frac{\sigma}{E}$, where $\sigma$ is stress and $E$ is Young's modulus; elastic axial strain is typically less than 1 percent [^R0377].
- Total stretch: $\lambda = \lambda^e \lambda^p$, where $\lambda$ is total stretch, $\lambda^e$ elastic stretch and $\lambda^p$ plastic stretch [^R0377].

# Practical guidance
- Increase blank holder force so that all areas plastically deform, which stabilised springback on the car roof, but check the forming limit curve to avoid cracking, as on the battery cover [^R0093].
- Prefer a station layout with more forming stations (6 rather than 4) to spread bending over a longer length, giving gentler plastic strain gradients and more stable dimensions [^R0352].

# Related concepts

- [multiplicative decomposition](/plasticity/multiplicative-decomposition.md)
- [large strain plasticity](/plasticity/large-strain-plasticity.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [springback](/springback_residual/springback.md)
- [strain localization](/formability_failure/strain-localization.md)
- [end flare](/springback_residual/end-flare.md)
- [forming station](/tooling_equipment/forming-station.md)
- [elastic isotropic hardening model](/hardening_microstructure/elastic-isotropic-hardening-model.md)
- [natural strain](/plasticity/natural-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 213
[^R0093]: Springback compensation of symmetrical and quasi-symmetrical sheet metal car body parts (2025), p. 4, 5
[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 5, 6
[^R0377]: Strain Hardening (Plasticity course notes) (2014), p. 5, 6
