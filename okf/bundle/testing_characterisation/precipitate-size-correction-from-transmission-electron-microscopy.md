---
type: Operation
title: precipitate size correction from transmission electron microscopy
description: Converting 2D projected precipitate dimensions in TEM foils to real 3D diameter and spacing.
tags: []
sources:
- id: R0010
  resource: /references/R0010.md
  title: Intermittent microplasticity in the presence of a complex microstructure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Converting 2D projected precipitate dimensions in TEM foils to real 3D diameter and spacing.

# Key facts

- The real precipitate thickness is obtained from measured thickness as t_r = t_m sin 54.74 deg, since 54.74 deg is the angle between {001} and {111} planes.[^R0010]

# Equations

- $d_r = \frac{2}{\pi}\left(d_m - t_f + \sqrt{(d_m - t_f)^2 + \pi d_m t_f}\right)$ — Real average precipitate diameter from measured diameter d_m and TEM foil thickness t_f[^R0010]

# Related concepts

- [transmission electron microscopy](/testing_characterisation/transmission-electron-microscopy.md)
- [precipitate shearability](/hardening_microstructure/precipitate-shearability.md)

[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 10
