---
type: Phenomenon
title: diffuse necking
description: Diffuse necking is the broad, distributed plastic instability in a sheet that precedes localized necking, typically predicted with Swift's criterion at a load maximum.
tags:
- necking
- plastic instability
- swift criterion
- sheet forming
- forming limit
sources:
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
- id: R0562
  resource: /references/R0562.md
  title: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Diffuse necking is a distributed plastic instability in a sheet under plane stress, in which thinning spreads broadly and symmetrically about the loading directions before strain localizes into a narrow neck. It occurs before localized necking and is commonly predicted with Swift's criterion, which assumes instability at a load maximum under proportional loading [^R0332][^R0285][^R0120]. In forming, the maximum allowable strain is governed by localized necking rather than by diffuse necking [^R0337][^R0407].

# Key facts

### Onset and criteria
- Under plane-stress loading, diffuse necking is the first unstable mode and begins when the algebraically largest strain reaches the value predicted by the tangent construction on the stress-strain curve for the prevailing stress ratio [^R0332].
- Diffuse instability is assumed to occur according to Swift's criterion for a sheet following Hill's 1948 yield surface [^R0120].
- Swift derived diffuse necking limit strains assuming instability occurs at a load maximum for proportional loading [^R0285].
- Considere observed that diffuse necking in a bar starts when the maximum tensile force is reached [^R0337].
- Experimental observations suggest that under biaxial loading diffuse necking is related to the maximum of the load component that occurs first, not simultaneous maxima [^R0337].
- The experimentally measured major strain at the discontinuity in strain history agreed well with the diffuse-necking strain predicted by theory (correlation coefficient about 0.99) [^R0332].
- Time dependent criteria tend to detect diffuse necking, which gives smaller, more conservative limit strains than the onset of localized necking [^R0507].

### Occurrence in forming and tests
- In punch stretching of securely clamped sheets, diffuse necking is the only possible instability because both principal strains are tensile everywhere, so localized necking cannot occur [^R0332].
- Diffuse necking is typically followed by localized necking in uniaxial tensile tests of sheet [^R0407].
- Diffuse necking appears before localized necking, and the maximum allowable strain in sheet metal forming is determined by localized necking [^R0337].
- In a real tensile strip with an imperfection, diffuse necking starts at the load maximum and the load then falls more rapidly than for a perfect strip [^R0562].
- The diffuse neck usually extends about the strip width and contributes little to overall elongation; post-uniform elongation depends on gauge length to width ratio [^R0562].

### Industrial acceptability
- In common industrial practice the presence of a diffuse neck in a formed part is considered acceptable [^R0407].
- Diffuse necking is the first plastic instability in forming, with deformation confined to a zone of the order of the part dimensions; it is generally acceptable in industrial practice [^R0337][^R0407].

# Equations
- Diffuse instability criterion: $\bar{\varepsilon}_{eq,inst}=Z-\varepsilon_{pre}$, where $\bar{\varepsilon}_{eq,inst}$ is the equivalent plastic strain at instability, $Z$ is the subtangent, and $\varepsilon_{pre}$ is the prestrain [^R0120].
- Stress-strain instability condition for a uniformly loaded sheet: $\frac{d\sigma}{\sigma}=\frac{d\varepsilon}{\ldots}$, where $\sigma$ is stress and $\varepsilon$ is strain as defined in the source; the source rendering is incomplete [^R0332].

# Related concepts

- [localized necking](/formability_failure/localized-necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [subtangent](/formability_failure/subtangent.md)
- [stress ratio](/plasticity/stress-ratio.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [considere criterion](/formability_failure/considere-criterion.md)
- [swift criterion](/formability_failure/swift-criterion.md)
- [limit point bifurcation](/formability_failure/limit-point-bifurcation.md)
- [plastic instability](/formability_failure/plastic-instability.md)

[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 5, 6
[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 1
[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 3, 16, 17, 19, 38, 39
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 2, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 205, 206
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 2, 10
[^R0562]: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5
