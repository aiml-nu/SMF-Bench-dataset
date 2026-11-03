---
type: Phenomenon
title: basal slip
description: Basal slip is dislocation glide on the {0001} basal plane in <1120> directions, a dominant deformation mode in hcp magnesium with a very low critical resolved shear stress.
tags:
- basal slip
- magnesium
- hcp
- slip systems
- schmid factor
- critical resolved shear stress
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Basal slip is dislocation glide on the {0001} basal plane of hcp magnesium, in the <a> (<1120>) directions. It is one of the active deformation modes of pure magnesium at room temperature [^R0131]. Its activity depends strongly on orientation through the Schmid factor [^R0131][^R0409].

# Key facts

### Activation and competition
- Basal <a>{0001}<1120> slip, prismatic slip, pyramidal <a+c> slip and tensile twinning were identified as the active deformation modes in pure magnesium at room temperature [^R0131].
- In rolled Mg plates, basal and prismatic slip compete with each other for in-plane deformation [^R0131].
- In rolled plate textures basal slip is the most active mode on average, attributed to its extremely low critical resolved shear stress [^R0131].
- Basal slip has the lowest critical resolved shear stress among the modes listed for hcp Mg and is the easiest slip mode in basal-textured sheet [^R0131][^R0409].

### Orientation dependence
- Basal slip is never active when loads are perpendicular to the basal plane, because the Schmid factor is zero [^R0131].
- In the studied grains, the observed basal system had a Schmid factor of about 0.12, while the highest-Schmid basal system had about 0.2 [^R0409].

### Temperature dependence
- Basal slip in magnesium is known to be essentially athermal at elevated temperature [^R0409].
- Notes on room-temperature activity [^R0131] and athermal behaviour at elevated temperature [^R0409] are both retained as reported by their sources.

# Equations
- Schmid factor $m = \cos\phi\cos\lambda$, where $\phi$ is the angle between the load axis and the slip plane normal and $\lambda$ is the angle between the load axis and the slip direction; basal slip is inactive when $m = 0$ (load perpendicular to the basal plane) [^R0131].
- Resolved shear stress $\tau = m\sigma$, where $\sigma$ is the applied uniaxial stress; yielding by basal slip occurs when $\tau$ reaches the critical resolved shear stress $\tau_{c}$ [^R0131][^R0409].

# Practical guidance
- Orientation of basal planes relative to the load controls whether basal slip is available; a basal-textured sheet favours basal slip because of its low critical resolved shear stress [^R0131][^R0409].

# Related concepts

- [prismatic slip](/hardening_microstructure/prismatic-slip.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [pyramidal slip](/hardening_microstructure/pyramidal-slip.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [non-basal slip](/plasticity/non-basal-slip.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 50, 53, 58, 93
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 26, 27, 28
