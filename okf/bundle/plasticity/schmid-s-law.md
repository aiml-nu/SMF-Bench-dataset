---
type: Model
title: schmid law
description: 'Schmid''s law: slip in a crystal starts when the resolved shear stress on a slip system reaches a critical value, with the most highly stressed system active.'
tags:
- schmid's law
- resolved shear stress
- slip
- single crystal
- bcc
- critical resolved shear stress
aliases:
- schmid's law
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Schmid's law is the classical rule that slip starts on a slip system when its resolved shear stress reaches a critical value, independent of the normal stress on the slip plane. The active slip systems are those with the highest resolved shear stress [^R0003][^R0403]. It serves as the baseline model for slip in single crystals [^R0003].

# Key facts

### Criterion
- A dislocation glides when its resolved shear stress reaches a critical value; active slip systems are those with the highest resolved shear stress [^R0003].
- Slip in a single crystal starts when the resolved shear stress on the best oriented slip system reaches the critical value [^R0403].
- The Sachs model applies the same idea by assuming glide in only the one system with the highest shear stress, i.e. the maximum Schmid factor [^R0407].

### Limits and disagreements
- In BCC metals the Schmid law is violated: non-glide stress components on secondary planes and normal stress perpendicular to the slip direction affect screw dislocation motion [^R0003].
- The physics-based model adds non-Schmid terms to describe BCC behaviour that departs from the Schmid law [^R0003].
- For CTZ microcrystals, the stress for ferroelastic domain nucleation showed no clear correlation with crystal orientation, so a Schmid-like law could not be established for this mechanism [^R0011].
- Typical slip assumptions: in fcc metals the {111}<110> glide systems are assumed active; in bcc metals the pencil glide {hkl}<111> is the best-fitting mode [^R0407].

# Equations
- $\tau_{crss}=\sigma_{ys}[\cos\psi\cos\lambda]_{max}$ [^R0403], where $\tau_{crss}$ is the critical resolved shear stress, $\sigma_{ys}$ is the yield strength of the single crystal, and $\psi$ and $\lambda$ are the orientation angles of the slip system relative to the loading axis; the maximum is taken over slip systems.

# Practical guidance
- Use the Schmid factor $[\cos\psi\cos\lambda]_{max}$ to identify the most highly stressed slip system when estimating single-crystal yield strength [^R0403].

# Related concepts

- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [slip system](/plasticity/slip-system.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [ferroelastic domain nucleation](/plasticity/ferroelastic-domain-nucleation.md)
- [crystal orientation](/testing_characterisation/crystal-orientation.md)
- [dislocation plasticity](/plasticity/dislocation-plasticity.md)
- [taylor model](/plasticity/taylor-model.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 24, 25, 26, 36, 41
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 115
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 35
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 70, 71, 83
