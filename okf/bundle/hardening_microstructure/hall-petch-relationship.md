---
type: Model
title: hall-petch relationship
description: 'Hall-Petch relationship: yield or twinning stress rises with decreasing grain size, but the relation breaks down at nanoscale grain sizes approaching dislocation dimensions.'
tags:
- hall-petch
- grain size
- strengthening
- twinning
- aluminum sheet
- nanostructured
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0375
  resource: /references/R0375.md
  title: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hall-Petch relationship describes how strength increases as grain size decreases, with stress scaling with grain size to the power -1/2. It is applied to slip and twinning stresses and to yield stress of aluminum sheet, where a friction term is added to the grain-size term. The relation is not valid when grain dimension approaches the size of dislocations.

# Key facts

### General behavior
- Strength increases with decreasing grain size [^R0004][^R0375]
- Breakdown occurs when grain dimension approaches dislocation size, disabling mechanisms that produce ductility and toughness in nanostructured materials [^R0004]
- In ECAP copper, cold rolling transformed equiaxed grains into a lamellar structure and raised yield strength by about 100 MPa, consistent with reduced boundary spacing and the Hall-Petch relationship [^R0098]

### Twinning versus slip
- The Hall-Petch relationship is obeyed for twinning stress, but the twinning slope is larger than the slip slope [^R0375]
- Reported twinning slopes are 79.2 MPa mm^0.5 for titanium and 21.6 MPa mm^0.5 for copper at 4 K, against slip slopes of 8.25 and 5.4 MPa mm^0.5 respectively [^R0375]
- Greater twin density is seen in copper and brass with grain sizes near 200 micrometres than in material with grain sizes near 10 micrometres [^R0375]

### Aluminum sheet
- For 5000 series sheet, yield stress is modelled as a frictional stress from solid-solution Mg plus k times grain size to the power -1/2, with k in MN m^-3/2 [^R0413]
- The Hall-Petch k constant is about 0.15 or less for non-Mg alloys but greater than 0.2 for Al-Mg alloys, so grain size contributes a larger share of strength in Al-Mg alloys [^R0413]
- Fitted values: k = 0.22 MN m^-3/2 and frictional stress 42.5 MPa for AA5754; k = 0.30 MN m^-3/2 and 57.6 MPa for AA5182 in the O temper [^R0413]

# Equations
- Yield stress: $\sigma_Y = \sigma_0 + k\, d^{-1/2}$, where $\sigma_Y$ is yield stress (MPa), $\sigma_0$ is friction stress (MPa), $d$ is grain size (m), and $k$ is a constant (MN m^-3/2) [^R0413]
- Twinning stress: $\sigma_T = \sigma_{T0} + k_T\, d^{-1/2}$, where $\sigma_T$ is twinning stress, $\sigma_{T0}$ is a friction-like stress, $d$ is grain size, and $k_T$ is the twinning Hall-Petch slope [^R0375]

# Practical guidance
- Reducing grain size raises strength, but below the dislocation-size scale the relation no longer holds and ductility and toughness mechanisms are lost [^R0004]
- For Al-Mg sheet, grain size has a larger effect on yield strength than in most other aluminum alloys [^R0413]

# Related concepts

- [nanocrystalline metal](/hardening_microstructure/nanocrystalline-metal.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [yield strength](/plasticity/yield-strength.md)
- [twinning stress](/hardening_microstructure/twinning-stress.md)
- [mechanical twinning](/hardening_microstructure/mechanical-twinning.md)
- [slip](/hardening_microstructure/slip.md)
- [solid solution hardening](/hardening_microstructure/solid-solution-hardening.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 2
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 2
[^R0375]: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews (), p. 6, 7
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 3
