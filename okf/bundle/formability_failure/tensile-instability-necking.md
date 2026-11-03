---
type: Phenomenon
title: tensile instability necking
description: Tensile instability (necking) is the onset of localised or diffuse neck formation in a tensile specimen at maximum load, where hardening balances the loss of cross-sectional area.
tags:
- necking
- tensile instability
- strain hardening
- power-law
- maximum load
- sheet metal
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tensile instability, or necking, is the point at which a uniaxially stretched specimen begins to localise deformation once the load reaches its maximum. At this point the strain hardening rate balances the reduction of cross-sectional area. For a power-law material the neck begins at a true strain equal to the strain hardening index n.

# Key facts
- Diffuse necking starts at maximum load, where the strain hardening rate balances the reduction of cross-sectional area [^R0151]
- Localised necking of a tensile strip begins when the load reaches its maximum, where strain equals the strain hardening index [^R0576]
- Instability is reached when the hardening rate equals the current stress [^R0151]
- For a power-law material sigma = K epsilon^n, the necking strain is independent of K [^R0151]
- For a power-law hardening material, the maximum load occurs at true strain equal to n [^R0576]
- In the nominal stress-strain curve the maximum is lower than in the true stress-strain curve, and necking appears as a local reduction in diameter before fracture [^R0151]
- With a prestrain eps0 present under load P = K eps^n A0 exp(-eps), the maximum load condition gives eps = n - eps0 [^R0576]

# Equations
- Necking strain for a power-law material: $\epsilon^{*} = n$, where $\epsilon^{*}$ is the uniform true strain at which necking begins and $n$ is the strain hardening exponent [^R0151]
- Maximum load condition in tension: $\frac{d\sigma}{\sigma} = -\frac{dA}{A} = d\epsilon$, where $\sigma$ is true stress, $A$ cross-sectional area and $\epsilon$ true strain [^R0151]
- Maximum load strain with prestrain: $\epsilon = n - \epsilon_0$, where $\epsilon_0$ is the prestrain [^R0576]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [formability](/formability_failure/formability.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)
- [hardening law](/hardening_microstructure/hardening-law.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 26
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 10, 11
