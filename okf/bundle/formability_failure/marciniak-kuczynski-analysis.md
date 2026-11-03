---
type: Model
title: Marciniak-Kuczynski analysis
description: Imperfection-based necking model in which an initial thickness or property groove in a narrow band grows relative to the homogeneous sheet outside it, used to predict forming limit strains.
tags:
- necking
- forming limit
- imperfection
- localization
- plane stress
- sheet metal
sources:
- id: R0333
  resource: /references/R0333.md
  title: Survey of Some Recent Work on the Mechanics of Necking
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
The Marciniak-Kuczynski (M-K) analysis is an imperfection-based method for sheet necking. It postulates an initial narrow band of nonhomogeneity, a thickness or property groove, across the sheet, and describes localization as growth of this band relative to the sheet remainder, which stays homogeneous. It is used to predict forming limit strains. [^R0333][^R0455][^R0456]

# Key facts
- The approach assumes plane stress with an initial thickness or property imperfection and solves the stress and strain increments at the neck in terms of prescribed strain increments outside the band. [^R0333]
- The analysis gives an extremely large effect of very small thickness imperfections on the limit strain, because of a square root dependence on the imperfection. [^R0333]
- The analysis is accurate only when the band width is larger than about four times the sheet thickness; otherwise it overestimates neck growth. [^R0333]
- The analysis assumes a band of width-to-thickness ratio large enough for the long-wavelength approximation and uses stress and strain averaged through the thickness. [^R0456]
- Experiments by Azrin and Backofen found that for most metals the results contradicted the Marciniak-Kuczynski trend, although that analysis used J2 flow theory. [^R0455]
- Using Hill's new yield criterion with an m value less than 2 in the M-K analysis drastically lowers the limit strain at balanced biaxial tension. [^R0456]

# Equations
- $\epsilon_1/N = 1 - \sqrt{2\xi/N}$, where $\epsilon_1$ is the limit major strain for sheet necking in plane strain, $\xi$ is the fractional thickness reduction of the imperfection at band start, and $N$ is the strain hardening exponent. [^R0333]

# Practical guidance
- Use the M-K prediction only when the band width exceeds about four times the sheet thickness, since otherwise neck growth is overestimated. [^R0333]

# Related concepts

- [necking](/formability_failure/necking.md)
- [imperfection sensitivity](/formability_failure/imperfection-sensitivity.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [sheet necking](/formability_failure/sheet-necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0333]: Survey of Some Recent Work on the Mechanics of Necking (1979), p. 9, 10
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 127, 128
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 144, 151, 152
