---
type: Model
title: maximum force criterion
description: A family of necking criteria that identify the onset of localized necking with a maximum of the load (force) during forming or tension, giving closed-form limit strains under restrictive assumptions.
tags:
- necking
- forming limit
- maximum force
- instability
- plane stress
- criterion
aliases:
- maximum punch force criterion
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The maximum force criterion associates the onset of necking with a maximum of a load quantity, either a single load component or two load components. Its members include Considère, Swift, Hill (1952) and Hora criteria. It yields closed-form forming limit expressions, but it relies on restrictive assumptions such as plane stress, rigid plasticity and isotropic hardening.

# Key facts

### Assumptions and scope
- Maximum force criteria give very attractive closed-form expressions but require restrictive assumptions such as plane stress, rigid plasticity, and isotropic hardening. [^R0337]
- They give closed-form analytical FLD predictions but are restricted to isotropic hardening, rigid plasticity and linear strain paths. [^R0337]
- Considère's criterion is restricted to uniaxial tension, and Hill's 1952 approach is restricted to negative minor strains. [^R0337]

### Variants
- Hora's criterion is the most widely used maximum force criterion. [^R0337]
- Swift's criterion assumes simultaneous stationary loads, which is rarely observed experimentally. [^R0337]

### Predicted behaviour
- For plane strain all maximum force criteria coincide at a limit strain equal to the hardening exponent n, so diffuse and localized necking tend to coincide in plane strain. [^R0337]
- The r45 anisotropy coefficient has no influence on maximum force criteria FLDs, and the forming limit in plane strain is insensitive to anisotropy. [^R0337]

### Experimental use in forming
- In punch tests the punch force rises to a maximum and drops suddenly when sheet failure occurs, so the peak can serve as a global necking criterion. [^R0507]
- The maximum force method gave scattered limit strain points for some samples because punch force is affected by factors such as lubrication, so it was judged unsuitable for AA5086. [^R0507]

# Equations
No equations are given in the source notes.

# Practical guidance
- Given the scatter caused by lubrication effects on punch force, the maximum force method was judged unsuitable for AA5086 in one study. [^R0507]
- Because of restrictive assumptions, results from these criteria should be checked against the assumptions of plane stress, rigid plasticity, isotropic hardening and linear strain paths. [^R0337]

# Related concepts

- [plastic instability](/formability_failure/plastic-instability.md)
- [necking](/formability_failure/necking.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [considere criterion](/formability_failure/considere-criterion.md)
- [swift criterion](/formability_failure/swift-criterion.md)
- [hill 1952 criterion](/formability_failure/hill-1952-criterion.md)
- [hora criterion](/formability_failure/hora-criterion.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [necking criterion](/formability_failure/necking-criterion.md)
- [lubrication](/tribology/lubrication.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 9, 10, 16
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 7, 9, 12
