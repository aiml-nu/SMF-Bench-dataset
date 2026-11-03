---
type: Model
title: control point
description: Representative toolpath points on each contour, chosen by clustering geometric parameters, at which elastic springback responses are computed and interpolated for other points.
tags: []
sources:
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Representative toolpath points on each contour, chosen by clustering geometric parameters, at which elastic springback responses are computed and interpolated for other points.

# Key facts

- Control points are the centre point and two boundary points of each segment, found by constrained agglomerative hierarchical clustering using distance to clamped boundary, local wall angle and contour curvature.[^R0079]
- The number of control points depends on geometry, e.g. 1 for a cone, 12 for a fish fin and 16 for a round-cornered pyramid.[^R0079]
- Responses at non-control points are obtained by linear interpolation between neighbouring control points.[^R0079]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)

[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 2, 3
