---
type: Property
title: root mean square deviation measure
description: Mass-weighted root mean square of node deviations from the desired geometry used to quantify how close a sprung part is to its target shape.
tags: []
sources:
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mass-weighted root mean square of node deviations from the desired geometry used to quantify how close a sprung part is to its target shape.

# Key facts

- A mass-weighted root mean square of nodal deviation distances can be used as a closeness measure but may give a low value even when a small area deviates strongly.[^R0088]
- The maximum deviation over the blank is a better single measure but the largest deviation may lie in an unimportant area, so visual inspection was used in the study.[^R0088]

# Equations

- $e_{rms}=\sqrt{\frac{\sum_i m_i e_i^2}{m_{total}}}$ — Mass-weighted root mean square deviation, where m_i is the mass of node i, e_i its distance from the desired geometry, and m_total the total blank mass[^R0088]

# Related concepts

- [springback](/springback_residual/springback.md)
- [tool compensation](/springback_residual/tool-compensation.md)

[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 6, 7
