---
type: Phenomenon
title: recrystallization
description: Recrystallization is the nucleation and growth of new strain-free grains that replace deformed grains, driven by stored energy and producing microstructural, texture and property changes.
tags:
- recrystallization
- annealing
- stored energy
- texture
- grain growth
- softening
aliases:
- recrystallisation
sources:
- id: R0005
  resource: /references/R0005.md
  title: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0378
  resource: /references/R0378.md
  title: Strain Hardening & Strength (Technical Tidbits Issue No. 17)
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Recrystallization is the formation and growth of new strain-free, dislocation-free grains in a deformed or recovered metal, which consume the old deformed grains. It is driven by stored energy from dislocations and occurs during annealing, or during deformation at elevated temperature (dynamic recrystallization). Unlike recovery, it is accompanied by nucleation of new grains and definite microstructural and texture changes.[^R0110][^R0112][^R0005][^R0031]

# Key facts

### Mechanism and driving force
- New dislocation-free grains nucleate in the deformed or recovered structure, then grow and consume the old grains, yielding a low dislocation density grain structure.[^R0112][^R0378]
- Stored energy from dislocations is the driving force for recrystallization, while grain boundary energy drives grain growth.[^R0112]
- A critical prior strain is required, and grain size after recrystallization depends on prior strain.[^R0112]
- Recrystallization under sliding with a relatively large normal load was linked to plastic strain energy density from dislocation activity close to the contacting surface.[^R0005]
- Particle stimulated nucleation in Al-Mn alloys can produce around 50% by volume of recrystallized grains.[^R0110]

### Temperature and kinetics
- Recrystallization temperature is related to the melting temperature, and the rate increases with annealing temperature.[^R0112]
- For a given cold work, recrystallization can be fast (minutes to hours) at high temperature or slow (days to months) at lower temperature.[^R0319]
- The handbook recrystallization temperature is the temperature at which recrystallization completes in one hour.[^R0319]
- Kinetics depend on cold work extent, temperature, time and composition.[^R0356][^R0319]
- Typical recrystallisation temperature for aluminium alloys lies between 613 K and 673 K.[^R0356]
- Recrystallization kinetics depend on both peak temperature and exposure time.[^R0356]
- AA6111 is sluggish: it does not fully recrystallize after 40 days at 325°C but recrystallizes completely within 30 minutes at 445°C.[^R0110]
- In the core AA6XXX, recrystallization onset is marked by a sharp hardness drop beyond about 325°C and a sharp FWHM drop near 325–341°C.[^R0110]
- In the inter-alloy region, recrystallization starts earlier, at about 300°C, with a rapid hardness drop up to about 350°C.[^R0110]
- Measured start temperatures were much lower than literature values for AA6111 (above 350°C) and AA3003 (above 400°C), attributed partly to Mg-containing dispersoid effects reported for AA3004.[^R0110]
- For cold strain below 20 percent, recrystallization of austenitic stainless steel is generally considered unlikely below about 1050 F in service.[^R0319]

### Microstructure and texture
- Recrystallization of an FCC material with copper-type rolling texture usually produces cube orientation grains; cube orientation strengthened between 306°C and 355°C in AA6XXX core.[^R0110]
- Weak cube and Goss components and a <100>//RD fibre texture indicated recrystallisation.[^R0356]
- Shear strain during combined loading of Ti-Cu bimetal triggers recrystallization and additional slip systems, causing yield surface anisotropy.[^R0100]
- Recrystallized grain size and texture of aluminum sheet are controlled by the prior precipitate and dispersoid distribution and substructure.[^R0413]
- The structure before final recrystallization, including secondary phase size and distribution and degree of cold work, controls the recrystallized microstructure.[^R0413]
- Heating rate can markedly affect recrystallization depending on prior processing route.[^R0413]
- Cold-rolled microstructure is elongated along the rolling direction; annealing at 550 C for 1 hour produces fine equiaxed grains, while 650 C for 1 hour produces much larger grains.[^R0485]

### Property effects
- Recrystallization produces a sharp drop in hardness and X-ray broadening, and it accelerates softening compared with recovery.[^R0110]
- All Ti-Cu specimens were fully recrystallized after plastic pre-deformation; greater shear strain amplitude increased recrystallization at the interface and material softening.[^R0100]
- Recrystallization to a finer grain size increases creep rate and decreases rupture strength.[^R0319]
- New grains with new dislocations grow within old deformed grains, restoring starting strength and elongation.[^R0378]
- In one study, recrystallization was an unwanted side effect of pulsing, judged by EBSD and strength tests; pulses above about 2000 A·ms/mm2 could potentially recrystallise the structure, and the 6578 A·ms/mm2 sample showed recrystallisation.[^R0356]

# Equations
- Thermal exposure indicator used for pulsing: $\text{A·ms/mm}^2$ (peak temperature and exposure time combined), where the value ~2000 A·ms/mm² marks the potential onset of recrystallization in aluminium alloys.[^R0356]

# Practical guidance
- Recrystallization temperature should be judged by time as well as temperature, since kinetics depend on both.[^R0356][^R0319]
- Control prior strain, precipitate and dispersoid distribution, and heating rate to control recrystallized grain size and texture.[^R0112][^R0413]
- Avoid recrystallization where a finer recrystallized grain size would reduce creep strength.[^R0319]

# Related concepts

- [cold working](/hardening_microstructure/cold-working.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [stored energy](/hardening_microstructure/stored-energy.md)
- [grain growth](/hardening_microstructure/grain-growth.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [recovery](/hardening_microstructure/recovery.md)
- [annealing](/hardening_microstructure/annealing.md)
- [plastic strain energy density](/hardening_microstructure/plastic-strain-energy-density.md)
- [dislocation traceline](/hardening_microstructure/dislocation-traceline.md)
- [hot working](/hardening_microstructure/hot-working.md)
- [slip system](/plasticity/slip-system.md)
- [texture analysis](/testing_characterisation/texture-analysis.md)

[^R0005]: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts (2022), p. 20, 21
[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 3
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 12, 13, 166, 167
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 27, 28, 32, 45, 47, 48, 95, 96, 98, 101, 118
[^R0112]: Introduction (Chapter 1) (2004), p. 3, 5, 6
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 6, 9
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 8
[^R0378]: Strain Hardening & Strength (Technical Tidbits Issue No. 17) (2010), p. 2
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 10
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 20
