---
type: Property
title: inhomogeneity factor
description: Ratio of groove (neck) thickness to uniform thickness used to model a pre-existing weakness and predict localised necking.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of groove (neck) thickness to uniform thickness used to model a pre-existing weakness and predict localised necking.

# Key facts

- Typical values are close to 1 (for example 0.9999 for a 1 mm sheet), and f less than 1 makes the groove yield first.[^R0412]
- The groove strain grows ahead of the uniform region and the groove eventually reaches plane strain, after which the groove strain parallel to it ceases and failure follows.[^R0412]

# Equations

- $f=\frac{t_B}{t_A}=\frac{\sigma_{1A}}{\sigma_{1B}}$ — Inhomogeneity factor: t_B is groove thickness, t_A uniform thickness; the stress ratio equals f because force per unit width is equal in both regions.[^R0412]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [localized necking](/formability_failure/localized-necking.md)
- [plane strain](/plasticity/plane-strain.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 137, 138, 139
