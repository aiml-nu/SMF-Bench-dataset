---
type: Process
title: complex shape forming
description: Forming of non-cylindrical shells such as square and elliptic panels, where wall failures, strain accumulation and draw-in behave differently from cylindrical forming.
tags:
- sheet metal
- deep drawing
- complex shapes
- elliptic shell
- square shell
- strain accumulation
sources:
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
Complex shape forming concerns the forming of non-cylindrical shells such as square and elliptic panels. In these parts, wall failures and strain accumulation dominate, and draw-in creates problems not seen in cylindrical forming. Severity of press forming does not always track the local size of the most severely deformed region.[^R0455][^R0456]

# Key facts

### Failures and limits
- Complex shape forming causes wall failures in deep drawing of elliptic and square shells.[^R0455][^R0456]
- Strain accumulation from external eccentric forces affects the stretching limit.[^R0456]
- Increasing blank size in the minor-axis direction of an elliptic shell increases the limiting depth.[^R0455]

### Strain behaviour
- In punch stretching of a complex shape, the total elongation of the diagonal can rise through external eccentric forces without increasing radial tension at the punch corner.[^R0455]
- In large square shells, peripheral strain can exceed radial strain near the punch profile, probably due to different shrink-flange resistance at corners and straight regions.[^R0456]

### Severity
- Severity of press forming in complex shapes does not always depend on the local size of the most severely deformed region.[^R0456]

# Practical guidance
- Increase the blank size in the minor-axis direction of an elliptic shell to increase the limiting depth.[^R0455]

# Related concepts

- [punch stretchability](/formability_failure/punch-stretchability.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [shrink flanging](/formability_failure/shrink-flanging.md)
- [strain distribution](/formability_failure/strain-distribution.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 40, 41, 42, 53, 54
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 40, 41, 42
