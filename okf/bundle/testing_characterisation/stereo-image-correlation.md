---
type: Test Method
title: stereo image correlation
description: Two-camera full-field optical measurement of 3D displacement and strain on a specimen surface using a random grey-level speckle pattern.
tags: []
sources:
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Two-camera full-field optical measurement of 3D displacement and strain on a specimen surface using a random grey-level speckle pattern.

# Key facts

- Single-camera 2D digital image correlation is limited to planar specimens with little out-of-plane motion; using two or more cameras (stereo-vision) overcomes this.[^R0054]
- Stereo correlation requires calibration of intrinsic camera parameters and the baseline transformation between cameras, done either per camera or jointly as a stereo rig.[^R0054]
- Full-field measurement lets measurement points be selected after the experiment, unlike strain gauges or extensometers which cannot capture localization well.[^R0054]
- The specimen surface must carry a random black and white speckle pattern so the software can match points by grey-level distribution.[^R0054]

# Related concepts

- [necking](/formability_failure/necking.md)
- [strain localization](/formability_failure/strain-localization.md)

[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 3, 4
