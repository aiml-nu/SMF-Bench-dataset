---
type: Phenomenon
title: size effect
description: Dependence of material plastic response, failure and formability on specimen or part size, which grows stronger as dimensions shrink toward the micron scale and grain size.
tags:
- size effect
- microforming
- flow stress
- grain size
- fracture
- scale effects
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0014
  resource: /references/R0014.md
  title: 'Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer)'
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The size effect is the dependence of material plastic response, fracture properties and formability on specimen or part size, becoming more pronounced as dimensions shrink. It is reported as increased flow stress and apparent yield strength at the micron scale, and as changes in behaviour when feature dimensions approach the grain size. In brittle fracture it arises from the sampled volume of material. [^R0011][^R0100][^R0014][^R0050][^R0358]

# Key facts

### Flow stress and plasticity
- Reducing sample size to the micron scale results in much higher stresses. [^R0011]
- The dependence of plastic response on specimen size becomes more pronounced as specimen size decreases. [^R0014]
- Flow stress decreases as the number of grains across the thickness decreases; a surface layer model explains this, since free surface grains harden less and have fewer obstructed dislocations. [^R0550]
- The size effect appears when only about 10 to 20 grains exist through the thickness. [^R0550]
- In thin samples, yield strength appears higher due to fewer available slip systems, with surface effects and grain size influential in micro- and nano-scale samples. [^R0100]
- The role of microstructure becomes more noticeable as specimen size decreases, so scale effects play a major role in micromechanical applications. [^R0014]

### Friction and microforming
- The proportion of friction force in drawing force increases with miniaturization. [^R0550]
- In micro-scale forming, the size effect influences anisotropy, flow stress, limit strains, damage accumulation and fracture mechanism. [^R0358]
- Microforming research has studied size effects on plastic deformation, formability, Hall-Petch behaviour, elastic recovery, surface roughness and hardness. [^R0358]

### Fracture
- In brittle fracture the size effect arises because the sampled volume of the plastic zone governs statistical failure, giving a K^4 B dependence. [^R0050]
- The local approach to fracture is not subject to size requirements on specimens as long as the same fracture mechanisms occur. [^R0050]
- Larger specimens can be more brittle when inertial effects are small, because the high-stress region at the notch root scales with specimen size while the material's brittle-fracture characteristic volume is fixed. [^R0050]
- When dynamic effects matter, a material length scale governs the size effect; no size effect appears for specimens smaller than this length. [^R0050]

# Equations
- $\sqrt{\sigma_0/(\rho\,\dot{\epsilon}_0)}$ is the inertia-related material length scale [^R0050], where $\sigma_0$ is yield strength, $\rho$ is density and $\dot{\epsilon}_0$ is the reference strain rate.
- $K^4 B$ is the brittle-fracture size dependence in the statistical volume argument [^R0050], where $K$ is the stress intensity factor and $B$ is specimen thickness.

# Practical guidance
- Account for the size effect when transferring laboratory fracture or toughness results to components, since failure strain or toughness depends on specimen size. [^R0050]

# Related concepts

- [intermittent plasticity](/plasticity/intermittent-plasticity.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [strain gradient plasticity](/plasticity/strain-gradient-plasticity.md)
- [beremin model](/formability_failure/beremin-model.md)
- [master curve](/formability_failure/master-curve.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [ductility](/formability_failure/ductility.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [yield strength](/plasticity/yield-strength.md)
- [sheet microforming](/process_design_simulation/sheet-microforming.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [grain number across thickness](/hardening_microstructure/grain-number-across-thickness.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 13
[^R0014]: Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer) (2011), p. 2
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 6, 16, 70
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 74
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 4
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 169, 170
