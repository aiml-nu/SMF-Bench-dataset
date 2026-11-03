---
type: Property
title: step down
description: Step-down is the vertical increment dz between successive contour levels (tool passes) in single point incremental forming (SPIF), governing formability, surface roughness, energy and forming time.
tags:
- spif
- incremental forming
- step down
- formability
- surface roughness
- forming time
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Step-down is the vertical increment dz between successive contour levels in single point incremental forming (SPIF). It is a key process parameter that affects formability, surface roughness, deformation energy, energy consumption and forming time.

# Key facts

### Formability
- Sheet formability decreases as the step down dz increases, because heavier deformation occurs with larger increments. [^R0492]

### Surface quality
- Surface roughness in AISF is mainly determined by the step size dz; roughness is higher for non-rotating tools. [^R0492]
- At a pitch of 0.13 mm, which is 1 percent of tool radius, ridging virtually disappeared in one surface roughness study. [^R0492]

### Energy and time
- Increasing the step-down size is an effective way to reduce deformation energy in SPIF. [^R0497]
- Doubling the feed rate and step-down increment roughly halves forming time, reducing total electric energy consumption. [^R0497]

# Practical guidance
- Larger step-down increments reduce deformation energy and forming time, but reduce formability; smaller dz improves formability and surface roughness. [^R0492][^R0497]
- Doubling feed rate and step-down together roughly halves forming time and total electric energy consumption. [^R0497]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [orange peel](/quality_defects/orange-peel.md)
- [deformation energy](/economics_sustainability/deformation-energy.md)
- [forming time](/rate_temperature/forming-time.md)
- [wall angle](/formability_failure/wall-angle.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 8, 10
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 23
