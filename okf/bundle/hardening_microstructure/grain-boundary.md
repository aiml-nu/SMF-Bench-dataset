---
type: Phenomenon
title: grain boundary
description: Grain boundaries are the interfaces between grains in a solid that hinder dislocation motion and influence hydrogen transport and intergranular cracking.
tags:
- grain boundary
- dislocation
- grain size
- strengthening
- hydrogen embrittlement
- cold rolling
sources:
- id: R0012
  resource: /references/R0012.md
  title: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys
- id: R0370
  resource: /references/R0370.md
  title: Ductility in Metals
- id: R0378
  resource: /references/R0378.md
  title: Strain Hardening & Strength (Technical Tidbits Issue No. 17)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A grain boundary is the interface between neighbouring grains (micro-crystals) in a solid. Solids formed by solidification consist of many grains separated by such boundaries[^R0370]. The boundaries hinder dislocation motion and so affect plastic deformation[^R0370][^R0378]. Their orientation and character also control hydrogen transport and susceptibility to intergranular cracking[^R0012].

# Key facts

### Dislocation interaction
- It is difficult for dislocations to cross a grain boundary[^R0370].
- Smaller-grained metals tend to be more difficult to deform plastically because grain boundaries impede dislocation motion[^R0370].
- Grain boundaries interfere with dislocation movement[^R0378].

### Effect of cold rolling
- Cold rolling creates a larger grain boundary area, which further inhibits subsequent dislocations and adds to strengthening[^R0378].

### Hydrogen and damage modelling
- In finite element models, grain boundaries are discretized with cohesive surface elements that capture hydrogen diffusion, trapping and mechanical damage[^R0012].
- Grain boundary type and orientation dependence of damage is identified as a modelling target[^R0012].

# Equations
None given in the notes.

# Practical guidance
- Model grain boundaries explicitly with cohesive surface elements when simulating hydrogen diffusion, trapping and damage[^R0012].

# Related concepts

- [dislocation](/hardening_microstructure/dislocation.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [cohesive zone model](/formability_failure/cohesive-zone-model.md)
- [hydrogen-assisted cracking](/formability_failure/hydrogen-assisted-cracking.md)
- [hydrogen diffusion](/hardening_microstructure/hydrogen-diffusion.md)
- [grain size](/hardening_microstructure/grain-size.md)

[^R0012]: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys (2020), p. 9, 13
[^R0370]: Ductility in Metals (2016), p. 3
[^R0378]: Strain Hardening & Strength (Technical Tidbits Issue No. 17) (2010), p. 1
