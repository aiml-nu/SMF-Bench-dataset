---
type: Operation
title: linear best fit method
description: Time-dependent necking onset method that finds the intersection of two straight lines fitted to the thinning rate, judged the most accurate and reproducible of the compared methods.
tags:
- necking onset
- thinning rate
- forming limit
- linear best fit
- ISO 12004-2
- punch position
sources:
- id: R0503
  resource: /references/R0503.md
  title: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The linear best fit method is a time-dependent approach for locating the onset of necking. It fits two straight lines to the thinning rate: one in the stable phase and one just before failure, and takes their intersection as the necking onset. It was judged the most accurate and reproducible of the methods compared.

# Key facts

### Basis and variables
- The method is based on Volk and Hora and uses the thinning rate rather than its acceleration, because the second derivative is noisier. [^R0503]
- Using punch position instead of time normalizes the time axis for different punch velocities. [^R0503]

### Modified version
- In the modified version, L1 is fitted between 4 mm and 2 mm before specimen failure. [^R0503]
- L2 is a gliding fit over about 0.1 mm punch-position windows (typically 3 points), taking the line with the largest gradient. [^R0503]
- The modified method gives a later onset of necking and thus higher forming limit strains than the original method. [^R0503]

### Performance
- It showed the most accurate evaluation in terms of reliability and reproducibility, with strains close to those in real formed components. [^R0503]
- It is the basis of the proposed new ISO 12004-2 method. [^R0503]

# Practical guidance
- Fit L1 between 4 mm and 2 mm before specimen failure in punch position, and use a gliding 0.1 mm window (typically 3 points) for L2, taking the line with the largest gradient. [^R0503]
- Use punch position rather than time as the axis when comparing tests at different punch velocities. [^R0503]

# Related concepts

- [thinning rate](/formability_failure/thinning-rate.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [unstable necking](/formability_failure/unstable-necking.md)
- [time dependent forming limit curve determination](/testing_characterisation/time-dependent-forming-limit-curve-determination.md)

[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 5, 7, 8
