---
type: Property
title: wear coefficient
description: The wear coefficient is a material-, surface- and environment-dependent constant in wear laws such as Archard's, usually determined experimentally and treated as uncertain.
tags:
- wear
- archard law
- tribology
- material coefficient
- uncertainty
- sheet metal forming
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The wear coefficient is a dimensionless or dimensional constant that quantifies wear in wear laws such as the Archard wear law, where it scales wear with contact pressure. It is usually measured experimentally and depends on material, surface and environment. A local (material) value is distinguished from a global (measured) value that depends on geometry. It is generally treated as an uncertain parameter.

# Key facts

### Definition and units
- The wear coefficient k_w is expressed in MPa^-1 [^R0024]
- Local material coefficient is intrinsic to the material, while the global value is measured from experiments and depends on geometry [^R0024]

### Sensitivity and identification
- In simulations, a local wear coefficient of 1e-7 MPa^-1 was used, and varying it between 1e-11 and 1e-7 MPa^-1 shifted predicted wear rate and material removal linearly [^R0024]
- The global wear coefficient was always higher than the local one (about 8.7e-7 to 9.7e-7 MPa^-1) and varied with indenter geometry (flat and cylindrical indenters) [^R0024]
- Relating the measured global coefficient to the local material coefficient is difficult because of coupling between surface geometry and wear evolution [^R0024]
- The global coefficient can be used for inverse identification of the local coefficient by minimising the error between predicted and measured global wear [^R0024]

### Experimental data and uncertainty
- Jendel compiled dry-condition experimental data into a wear map showing variability of the wear coefficient, which is widely applied in railway research [^R0023]
- Because wear coefficient maps derive from limited data, the coefficient is regarded as uncertain; Kriging-based methods give its distribution across velocity and pressure [^R0023]
- In one nanocomposite-coating study, the wear coefficient increased with the friction coefficient [^R0023]

# Equations
- Rolling-contact form (as given in the source): $k = (\Delta w / a)\, H / p_0^{2}$, where $k$ is the wear coefficient, $\Delta w$ the thickness removed per cycle, $a$ the semi-contact width, $H$ the hardness and $p_0$ the peak pressure [^R0023]
- Global wear coefficient: $K_w = \frac{\Delta w}{P_v \bar{u}_x}$, where $K_w$ is the global wear coefficient, $\Delta w$ the total material removal, $P_v$ the end-of-test normal force and $\bar{u}_x$ the imposed sliding displacement [^R0024]

# Practical guidance
- Where wear coefficient maps are derived from limited data, treat the coefficient as an uncertain parameter and consider distributions across velocity and pressure [^R0023]
- Use the global coefficient, measured from experiments, for inverse identification of the local material coefficient by minimising the error between predicted and measured global wear [^R0024]

# Related concepts

- [archard wear law](/tribology/archard-wear-law.md)
- [archard wear equation](/tribology/archard-wear-equation.md)
- [hardness](/testing_characterisation/hardness.md)
- [wear rate](/tribology/wear-rate.md)
- [material removal](/tribology/material-removal.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 4, 5
[^R0024]: A variational method to wear with embedded roughness (2025), p. 14, 16, 18, 19
