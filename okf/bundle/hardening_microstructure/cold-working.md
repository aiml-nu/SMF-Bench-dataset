---
type: Process
title: cold working
description: Cold working is plastic deformation of metal below its recrystallization temperature, usually at or near room temperature, which strain hardens the metal.
tags:
- cold working
- metal forming
- strain hardening
- recrystallization
- residual stress
- forming temperature
aliases:
- cold work
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0368
  resource: /references/R0368.md
  title: Concept of Strain Hardening and Effects of Mechanical Working
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0378
  resource: /references/R0378.md
  title: Strain Hardening & Strength (Technical Tidbits Issue No. 17)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cold working is plastic deformation of metal below its recrystallization temperature, usually at or near room temperature. It is typically defined as forming below about 0.3 Tm, where Tm is the absolute melting temperature. Because atoms cannot rearrange at this temperature, dislocations remain and strengthen the metal.[^R0403][^R0031][^R0376]

# Key facts

### Temperature range
- Cold working is forming below 0.3 Tm (Tm in K); hot working lies between 0.5 Tm and 0.75 Tm, and warm working lies between them.[^R0403]
- Cold working is typically below 0.3 Tm, where Tm is the absolute melting temperature.[^R0133][^R0403]
- Slightly elevated temperatures may be used to increase ductility and reduce strength, while still being classed as cold working.[^R0031]

### Effects on properties
- Cold work increases yield strength, tensile strength and hardness, and decreases ductility and impact toughness.[^R0319]
- Cold working enhances strength and surface finish but loses ductility.[^R0403][^R0325]
- As percent cold reduction increases, strength increases but total elongation decreases.[^R0378][^R0368]
- Strength gains show diminishing returns at higher cold reductions because fewer free dislocations remain to become entangled.[^R0378]
- Cold work decreases resistance to pitting corrosion and increases cracking susceptibility in the heat affected zone of welds.[^R0319]
- Only a small fraction of the cold work energy becomes heat; the rest is stored by distorting the microstructure, leaving residual stress and strain.[^R0319][^R0031]
- Cold work effects depend on the amount of deformation, service temperature and duration, and alloy composition, and can be unstable or unpredictable long term.[^R0319]
- Cold working changes in grain structure are more appreciable than those from hot working.[^R0368]
- Cold working gives enhanced properties due to the strain hardening effect, whereas hot working yields uniform properties through recrystallised fine equiaxed grains.[^R0368]

### Comparison with hot working
- Compared with hot working, cold working needs no heating, gives better surface finish, better dimensional control (often no secondary machining), better reproducibility, higher strength, fatigue and wear properties, and directional properties.[^R0031]
- Cold working gives better dimensional accuracy, closer tolerances and better surface finish than hot working.[^R0133][^R0325]

### Requirements and limitations
- Cold working requires higher forces and heavier, more powerful equipment.[^R0031][^R0133][^R0325]
- Cold working needs clean, scale-free surfaces.[^R0031][^R0133]
- Strain hardening limits the total forming possible, sometimes requiring cold forming-annealing-cold forming cycles.[^R0325]
- Cold-worked metal is harder to deform further, so recrystallization annealing is needed for further forming.[^R0403]
- Cold forming is generally better suited to large-scale production because of the cost of equipment and tooling.[^R0031]

### Examples and measures
- Rod/wire drawing is usually a cold working operation, which improves strength, hardness and surface finish.[^R0403]
- Cold rolling compresses the strip between rollers under heavy pressure, making it longer and thinner with elongated grains; the larger grain boundary area further inhibits dislocations.[^R0378]
- Cold working is an effective hardening method for austenitic stainless steels such as 304, which cannot be hardened by heat treatment.[^R0319]
- Percent cold working is the percent reduction in height of a cylindrical specimen compressed at room temperature (for example 10%, 20%, 30%). With increasing percent cold working, elongation decreases while UTS, yield strength and hardness increase, and specimen diameter increases.[^R0368]
- The effect of cold working on yield strength and elongation differs by material.[^R0376]

# Equations
- $T_r \approx 0.4\,T_m$ gives the recrystallization temperature of pure metals, where $T_r$ is the recrystallization temperature (K) and $T_m$ is the melting temperature (K).[^R0403]

# Practical guidance
- Use recrystallization annealing when further forming is required after cold working.[^R0403][^R0325]
- Plan for higher forces and power, and keep surfaces free of scale and dirt before cold forming.[^R0031][^R0133]
- Account for reduced ductility and possible residual stresses, and consider intermediate annealing when strain hardening limits forming.[^R0031][^R0325]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [hot working](/hardening_microstructure/hot-working.md)
- [annealing](/hardening_microstructure/annealing.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [residual stress](/springback_residual/residual-stress.md)
- [warm working](/rate_temperature/warm-working.md)
- [ductility](/formability_failure/ductility.md)
- [recrystallization annealing](/hardening_microstructure/recrystallization-annealing.md)
- [recovery](/hardening_microstructure/recovery.md)
- [creep](/rate_temperature/creep.md)
- [grain structure](/hardening_microstructure/grain-structure.md)
- [ductile material](/plasticity/ductile-material.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 3
[^R0133]: Fundamentals of Metal Forming (), p. 19, 24
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 5
[^R0325]: Metal forming processes (lecture slides) (), p. 4
[^R0368]: Concept of Strain Hardening and Effects of Mechanical Working (), p. 1, 2
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 3
[^R0378]: Strain Hardening & Strength (Technical Tidbits Issue No. 17) (2010), p. 1, 2
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 58, 59, 60, 73, 74, 154
