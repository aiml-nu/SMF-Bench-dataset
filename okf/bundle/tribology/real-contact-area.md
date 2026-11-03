---
type: Property
title: real contact area
description: The true load-bearing asperity contact area between rough surfaces, a fraction of the apparent or nominal area that governs friction, thermal and electrical contact behaviour.
tags:
- friction
- asperity contact
- real contact area
- surface roughness
- contact mechanics
- tribology
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
- id: R0458
  resource: /references/R0458.md
  title: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The real contact area is the actual load-bearing area where asperities of rough surfaces touch, and it is much smaller than the apparent or nominal interface area. It is the sum of elastic and plastic microcontact areas and controls friction, load support, and thermal and electrical contact resistance. It must be measured or calculated to obtain shear stress from friction.[^R0029][^R0458]

# Key facts

### Definition and relation to nominal area
- Real contact area is the fraction of the apparent contact area where asperities actually touch, much smaller than the apparent area due to roughness.[^R0029]
- Thermal and electrical resistivity of a contact are directly related to the real contact area.[^R0029]
- The real contact area ratio is real contact area divided by nominal contact area, and it increases with average pressure.[^R0458]

### Pressure and contact pattern
- For rolled specimen B, the real contact area ratio increased linearly with average pressure from about 19 to 36 MPa.[^R0458]
- Real contact zones are isolated at low pressure and connect into closed pockets at higher pressure; at about 59 MPa the contact ratio was about 0.7.[^R0458]

### Elastic and plastic contact
- The elastic contact area fraction is zero until the largest microcontact becomes elastic, then grows rapidly with decreasing surface interference, so elastic contact dominates at larger interference values.[^R0078]
- In Hertzian contacts, elastic contact area grows sublinearly with load (roughly proportional to load to the power 2/3), so the friction coefficient decreases with increasing surface interference in the elastic regime.[^R0078]

### Roughness and friction
- Smooth-surface contact has a larger real contact area than rough-surface contact; the coefficient of friction at zero roughness was about 8% higher than at 151 nm roughness.[^R0020]
- Frictional resistance depends on the real contact area, which changes through roughening and flattening of asperities during sliding, normal load and stretching.[^R0473]
- Flattened surfaces show a higher coefficient of friction, while roughening of asperities decreases the real contact area and friction.[^R0473]

### Model selection
- Hertzian contact area is usable when surface roughness is much smaller than the Hertzian elastic deformation depth; if roughness is more than about 10 times that depth, the Greenwood-Williamson asperity model is suggested.[^R0020]

# Equations
- Elastic real contact area fraction: $A_{r,e}=\frac{(D-1)}{2(3-D)}a'_L\left[1-\left(\frac{a'_c}{a'_L}\right)^{(3-D)/2}\right]$, where $A_{r,e}$ is the elastic real contact area fraction, $D$ the fractal dimension, $a'_L$ the largest truncated contact area and $a'_c$ the critical truncated contact area separating elastic and plastic microcontacts.[^R0078][^R0078]
- Plastic real contact area fraction: $A_{r,p}=\frac{D-1}{3-D}a'_L\left(\frac{a'_c}{a'_L}\right)^{(3-D)/2}$, applying to microcontacts smaller than the critical size $a'_c$.[^R0078]
- Real contact area ratio: $\frac{A_{re}}{A_N}$, where $A_{re}$ is the real contact area and $A_N$ the nominal contact area.[^R0458]

# Practical guidance
- Use the Hertzian contact area model only when surface roughness is much smaller than the Hertzian elastic deformation depth; if roughness exceeds about 10 times that depth, use the Greenwood-Williamson asperity model.[^R0020]

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [hertzian contact](/plasticity/hertzian-contact.md)
- [average contact pressure](/plasticity/average-contact-pressure.md)
- [greenwood-williamson model](/plasticity/greenwood-williamson-model.md)
- [microslip](/tribology/microslip.md)
- [asperity contact](/process_design_simulation/asperity-contact.md)
- [elastic contact](/plasticity/elastic-contact.md)
- [plastic contact](/plasticity/plastic-contact.md)
- [fractal dimension](/process_design_simulation/fractal-dimension.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [adhesion](/tribology/adhesion.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 5, 10
[^R0029]: Interface modeling: friction and wear (2009), p. 18
[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 7, 8, 9
[^R0458]: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming (1995), p. 2
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 4
