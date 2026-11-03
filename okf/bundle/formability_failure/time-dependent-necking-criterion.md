---
type: Model
title: time-dependent necking criterion
description: The time dependent necking criterion detects necking onset from the temporal evolution of strain (acceleration or rate peaks) rather than from a single frame, and reads limit strains at the fracture point at that time.
tags:
- necking
- forming limit
- time dependent
- strain rate
- digital image correlation
- sheet metal
aliases:
- time dependent necking criterion
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The time dependent necking criterion is a temporal method for detecting necking onset in sheet metal tests. Instead of relying on a single image frame, it tracks strain history and locates onset from the peak of a strain-based regression coefficient or strain rate. Limit strains are then taken at the fracture point at that moment. The method is applicable under through-thickness strain gradients.

# Key facts

### Standardization
- The time dependent method is not yet standardized in ISO 12004-2 and was presented by Merklein et al. [^R0507]

### Detection principle
- Onset of necking is taken at the maximum of the linear regression coefficient of major strain acceleration, after which the acceleration rises drastically [^R0507]
- The method identifies necking onset from the maximum of strain rate at the neck zone boundary and takes limit strains at the fracture point at that time [^R0055]

### Test results
- Marciniak test on AA5086: the time dependent method gave the most conservative limit strains and the lowest critical time [^R0507]
- Nakajima test: results were similar to the position dependent method on the left (uniaxial) side and slightly higher limit strains on the right (biaxial) side [^R0507]
- Stretch-bending of 7075-O at 1.6 mm: reasonable scatter, predicted negative minor limit strains consistent with near plane-strain experiments, whereas the ISO method gave positive minor strains [^R0055]
- Time-dependent methods based on major strain and on thickness strain gave almost identical limit strains; smaller punch radii gave higher limit strains in stretch-bending [^R0055]

# Equations
No equations are given in the source notes.

# Practical guidance
- Use the time dependent method when a single-frame criterion is unsuitable, for example when through-thickness strain gradients are present, since the notes state it is applicable under these conditions [^R0507]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [iso 12004-2 standard](/testing_characterisation/iso-12004-2-standard.md)
- [strain gradient](/formability_failure/strain-gradient.md)
- [necking criterion](/formability_failure/necking-criterion.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 76, 77, 78
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 4, 5, 8, 11, 12
