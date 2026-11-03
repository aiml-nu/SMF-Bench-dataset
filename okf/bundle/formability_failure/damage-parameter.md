---
type: Property
title: damage parameter
description: A ductile damage measure, notably the Cockcroft-Latham criterion, used in FEA with critical values to predict cracking and ductile fracture in rolling and wiredrawing.
tags:
- damage parameter
- cockcroft-latham
- ductile fracture
- fea
- wiredrawing
- rolling
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The damage parameter is a ductile damage measure used in finite element analysis to predict where cracking or ductile fracture may start in forming processes. The Cockcroft-Latham criterion combines the largest tensile principal stress with the effective strain imposed while stressed. Its values are compared with critical values to indicate the onset of failure in simulations.

# Key facts

### Definition and formulation
- The Cockcroft-Latham damage parameter depends on the largest principal stress when it is tensile and on the effective strain imposed while stressed [^R0317]
- A critical value of the damage parameter is used to indicate the onset of failure in forming simulation [^R0317]

### Rolling
- In light-pass slab rolling the highest damage parameter occurs at slab edges and surface [^R0317]
- In normal-draft slab rolling (12.5% reduction) the damage parameter peaks in the core and is about ten times higher than in the light pass [^R0317]
- In cold strip rolling the highest damage parameter occurs in the strip surface layer but is much smaller than in slab rolling, so cracking risk is low [^R0317]

### Wiredrawing
- Chevron cracks in wiredrawing are explained by maximum principal stress, and damage parameter values are used in FEA to show where cracking can occur [^R0317]
- With small reduction and large die cone angle, the damage parameter peaks along the wire axis at periodic intervals, which may explain periodically spaced chevron cracks [^R0317]
- In normal wiredrawing the damage factor is predicted to be higher at the wire centre than in the high-alpha low-reduction case [^R0317]
- FEM damage distributions for normal wiredrawing and for low reduction with high alpha are rather similar [^R0317]

# Equations
- Cockcroft-Latham type damage parameter (form not given in the source notes): $D = \int_0^{\bar{\varepsilon}} \sigma_1^{+}\, d\bar{\varepsilon}$, where $\sigma_1^{+}$ is the largest tensile principal stress and $\bar{\varepsilon}$ is the effective strain imposed while stressed; $D$ is compared with a critical value $D_c$ to indicate failure onset

# Practical guidance
- Use damage parameter values in FEA together with a critical value to identify locations where cracking can occur [^R0317]

# Related concepts

- [chevron cracking](/quality_defects/chevron-cracking.md)
- [wiredrawing](/plasticity/wiredrawing.md)
- [maximum principal stress](/plasticity/maximum-principal-stress.md)
- [light pass slab rolling](/quality_defects/light-pass-slab-rolling.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 382, 383, 386, 404, 421, 439, 466, 468, 475
