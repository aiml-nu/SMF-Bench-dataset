---
type: Operation
title: ransac algorithm
description: Iterative robust fitting that separates inliers from outliers in measured data.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Iterative robust fitting that separates inliers from outliers in measured data.

# Key facts

- RANSAC fits a model only to inlier points and ignores outliers, making it much less affected by noise than least squares.[^R0550]

# Equations

- $K = \frac{\log(1-p)}{\log(1-(1-b)^k)}$ — Number of iterations K needed so that probability p of at least one outlier-free sample is achieved, with inlier probability a = 1-b and k minimum points.[^R0550]

# Related concepts

- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 57, 58
