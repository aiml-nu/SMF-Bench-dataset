---
type: Phenomenon
title: tensile instability
description: Tensile instability is the onset of necking under uniaxial tension, where hardening can no longer offset the load drop from cross-section reduction, giving the maximum load point.
tags:
- necking
- tensile instability
- considere condition
- sheet forming limits
- marciniak-kuczynski
- hardening
sources:
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0574
  resource: /references/R0574.md
  title: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0575
  resource: /references/R0575.md
  title: Preface to the second edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tensile instability is the onset of necking under uniaxial tension, at the point of maximum load. It occurs when strain hardening can no longer compensate for the reduction of cross-section. In thin sheet it is a localised necking-type instability that governs the limits of many sheet forming processes.[^R0374][^R0412][^R0574]

# Key facts
- The Considere condition states that tensile instability (maximum load) occurs when the true stress equals the true strain hardening rate.[^R0374]
- At onset of necking the force increment is zero, and hardening no longer compensates the cross-section reduction.[^R0412]
- Identifying the limits of each sheet forming process entails a detailed study of tensile instability in thin sheet.[^R0574][^R0575]
- In the source book, tensile instability in thin sheet is analysed following the Marciniak-Kuczynski theory.[^R0574]
### Strain rate dependence
- The uniform strain at maximum load moves to smaller strains with increasing strain rate for bcc metals.[^R0374]
- The uniform strain at maximum load moves to larger strains with increasing strain rate for fcc metals.[^R0374]

# Equations
- Considere condition: $\sigma = \dfrac{d\sigma}{d\varepsilon}$, where $\sigma$ is the true stress and $d\sigma/d\varepsilon$ is the true strain hardening rate at the tensile maximum load point.[^R0374]
- Tensile instability condition: $\frac{1}{\sigma}\frac{d\sigma}{d\varepsilon}=1$, where $\sigma$ is the flow stress and $\varepsilon$ is the true strain.[^R0412]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [adiabatic shear banding](/formability_failure/adiabatic-shear-banding.md)
- [necking](/formability_failure/necking.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [marciniak kuczynski theory](/formability_failure/marciniak-kuczynski-theory.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [mechanics model](/process_design_simulation/mechanics-model.md)

[^R0374]: High strain rate properties of metals and alloys (2008), p. 2, 12
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 175
[^R0574]: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
[^R0575]: Preface to the second edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
