---
type: Phenomenon
title: strength differential effect
description: The strength differential effect is the difference between yield (flow) stress in uniaxial tension and uniaxial compression, which breaks tension-compression symmetry and affects elastic range, plastic flow and localization.
tags:
- strength differential
- yield asymmetry
- hcp metals
- twinning
- non-normality
- localization
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strength differential (SD) effect is the difference between yield and flow stress in uniaxial tension and uniaxial compression of some metals. It is most pronounced in hexagonal close-packed metals, where twinning and texture evolution produce tension-compression yield asymmetry. For isotropic materials it produces an asymmetric elastic range that classical Huber-Mises theory does not capture.[^R0043][^R0049][^R0047]

# Key facts

### Occurrence
- Yield and subsequent flow stress of some metals differ between uniaxial compression and uniaxial tension.[^R0043]
- The effect is mostly seen in hexagonal close-packed metals such as magnesium and titanium alloys.[^R0043]
- Twinning and texture evolution cause the tension-compression yield asymmetry in HCP metals.[^R0043]
- In isotropic materials the SD effect makes tensile and compressive yield stresses differ, causing asymmetry of the elastic range.[^R0049]

### Parameterisation
- The strength differential parameter k is 0 for no SD effect and increases with the tension-to-compression yield contrast; k=0.355 corresponds to sT/sC=1.238 and k=0.9 to sT/sC=1.41.[^R0055]
- For 2024-T351 aluminium the compressive yield stress was 407.49 MPa versus 384.05 MPa in tension, giving k of about 1.06.[^R0049]

### Modelling and effects
- Simulating Inconel 718 tubes with k = 1.1 gave excellent agreement with experiments for compression followed by torsion, whereas k = 1.0 (no SD effect) did not.[^R0049]
- In an asymmetric model the yield stress in compression is larger than in tension for alpha = 0, and equi-biaxial tension yields higher than equi-biaxial compression, as observed in titanium sheet.[^R0047]
- The SD effect introduces non-normality of plastic flow and can allow localization with positive hardening.[^R0455][^R0456]
- A small SD effect of about 0.06 (modelled as a small non-normality parameter) with steel (shear modulus 82400 MPa) and flow stress 1400 MPa gives a critical hardening rate of about 42.6 MPa under plane strain.[^R0455][^R0456]

# Equations
- Strength differential parameter: $k$, where $k=0$ means no SD effect and $k$ grows with the ratio $s_T/s_C$ (values from the notes: $s_T/s_C=1.238$ gives $k=0.355$; $s_T/s_C=1.41$ gives $k=0.9$).[^R0055]
- Yield stress ratio: $s_T/s_C$, tensile yield stress over compressive yield stress.[^R0055]

# Practical guidance
- Include the SD effect (k different from 1.0 in the cited model) when simulating HCP metals or materials with compression-tension asymmetry; the Inconel 718 study found k = 1.1 necessary for good agreement.[^R0049]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [generalized yield surface](/plasticity/generalized-yield-surface.md)
- [anisotropic yield function](/plasticity/anisotropic-yield-function.md)
- [hcp crystal structure](/plasticity/hcp-crystal-structure.md)
- [yield function](/plasticity/yield-function.md)
- [burzynski yield condition](/plasticity/burzynski-yield-condition.md)
- [huber mises yield criterion](/plasticity/huber-mises-yield-criterion.md)
- [pressure sensitive yielding](/plasticity/pressure-sensitive-yielding.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [localization condition](/formability_failure/localization-condition.md)
- [vertex yield model](/plasticity/vertex-yield-model.md)
- [localization of plastic flow](/formability_failure/localization-of-plastic-flow.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 1, 15, 16
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 3, 7
[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 1, 2, 4, 7
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 37
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 256
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 256
