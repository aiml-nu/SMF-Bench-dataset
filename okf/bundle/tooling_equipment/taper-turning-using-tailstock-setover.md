---
type: Operation
title: taper turning using tailstock setover
description: Creating a taper by offsetting the tailstock center toward the operator by a calculated setover amount.
tags: []
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Creating a taper by offsetting the tailstock center toward the operator by a calculated setover amount.

# Key facts

- Setover is computed as TPF times L divided by 2 (equivalently TPF times L over 24 with L in inches), and the tailstock is offset toward the operator for external tapers.[^R0328]
- Test cuts and measurement are used to fine-tune the setover until the taper is correct.[^R0328]

# Equations

- $TSO = \frac{TPF \times L}{2}$ — Tailstock setover TSO from taper per foot TPF and taper length L in inches (alternate form divides by 24).[^R0328]

# Related concepts

- [taper](/tooling_equipment/taper.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 128, 129, 130
