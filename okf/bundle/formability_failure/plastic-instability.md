---
type: Phenomenon
title: plastic instability
description: Loss of stability of plastic flow, where deformation localises into a neck or strain band that grows rapidly and leads toward fracture.
tags:
- necking
- instability
- formability
- strain localisation
- ductile fracture
- sheet metal
sources:
- id: R0127
  resource: /references/R0127.md
  title: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic instability is the loss of stability of plastic deformation, in which uniform flow localises into a neck or highly concentrated strain band [^R0339][^R0403]. The onset of localisation is treated as an instantaneous metric governed by the local boundary conditions of the forming process [^R0127]. Once localisation begins, the neck grows rapidly and the material progresses toward fracture [^R0403].

# Key facts

### Onset and sequence
- The final (strong) instability occurred after necking, although the onset of permanent instability occurred before necking, suggesting a critical stress gradient is needed for strong instability [^R0339].
- Typical sequence in tension and torsion: uniform plastic flow, serrated flow, uniform flow, localisation of gross flow (persistent weak instability), then strong instability leading to fracture [^R0339].
- Necking results from a trade-off between strain hardening and applied stress; when the stress rise is outweighed by declining hardening, the material becomes unstable and localised deformation starts from small defects [^R0371].
- At the onset of necking the rate of change of true stress with true strain equals the true stress, which corresponds to the ultimate tensile strength [^R0403].
- Under in-plane stretching necking is homogeneous and occurs simultaneously, whereas under combined bending and stretching necking can be suppressed or delayed [^R0127].

### Occurrence and influencing factors
- Instabilities were observed in both single-phase and two-phase alpha-beta copper-zinc alloys, contradicting an earlier literature claim that two-phase alloys do not show them [^R0339].
- The material behaves like an ideal plastic body (no strain hardening) before it becomes susceptible to plastic instability in pure shear [^R0339].
- Strain localisation is promoted by large inclusions, triaxial stresses such as sharp notches and cracks, and by low strain hardening and low strain rate hardening [^R0371].
- Increasing interstitial content delays the onset of instability in steels; dynamic strain ageing initially raises the strain hardening rate [^R0371].

### Consequences
- Localised flow produces microstructural damage and pore formation; since ductile failure involves pore/void formation and coalescence, plastic instability plays an important role in fracture [^R0339].
- Materials with low resistance to plastic instability may fail by catastrophic shear, so resistance to instability is an important serviceability parameter, especially at high strength [^R0339].

### Prediction criteria
- Three classes of instability criteria are used to predict necking and sheet forming limits: maximum force, initial defect (Marciniak-Kuczynski), and bifurcation [^R0337].
- The predicted final forming limit may depend more on the chosen instability approach than on the constitutive model used in the simulation [^R0337].
- Because it is an instantaneous metric, plastic instability must be considered in part feasibility assessment [^R0127].

# Equations
- Condition for plastic instability in tension: $\frac{d\sigma}{d\varepsilon}=\sigma=\sigma_{UTS}$, where $\sigma$ is true stress, $\varepsilon$ is true strain, and $\sigma_{UTS}$ is the ultimate tensile strength [^R0403].
- Rate of decrease of true stress with instantaneous cross-sectional area at necking: $\frac{d\sigma}{dA}=-\frac{\sigma}{A}$, where $A$ is the instantaneous cross-sectional area [^R0403].

# Practical guidance
- Consider plastic instability in part feasibility assessment, since it is governed by the forming process boundary conditions [^R0127].
- Select the instability criterion (maximum force, Marciniak-Kuczynski, or bifurcation) with care, because it can influence the predicted forming limit more than the constitutive model [^R0337].
- Treat resistance to instability as a serviceability parameter, particularly for high-strength materials [^R0339].

# Related concepts

- [necking](/formability_failure/necking.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [boundary conditions](/formability_failure/boundary-conditions.md)
- [hillier instability framework](/formability_failure/hillier-instability-framework.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [maximum force criterion](/formability_failure/maximum-force-criterion.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [bifurcation theory](/formability_failure/bifurcation-theory.md)
- [stress gradient](/formability_failure/stress-gradient.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 4, 7, 22
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 16
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 4, 11, 66, 68, 69, 70, 71
[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 2, 4
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 48, 49, 50
