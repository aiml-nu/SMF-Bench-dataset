---
type: Equation
title: spindle speed calculation
description: Rule for converting cutting speed in surface feet per minute to spindle speed in rpm based on cutter diameter.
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

Rule for converting cutting speed in surface feet per minute to spindle speed in rpm based on cutter diameter.

# Key facts

- Spindle speed is set from the recommended surface feet per minute and the cutter diameter; for a 1 inch carbide cutter in aluminum at 500 SFPM the spindle speed is about 1,909 rpm.[^R0328]
- Higher spindle speeds can reduce tool marks and improve surface finish, but excessive rpm causes overheating and premature tool wear.[^R0328]

# Equations

- $RPM = \frac{FPM \times 12}{\pi \times D}$ — RPM is spindle speed in rev/min, FPM is cutting speed in feet per minute, D is cutter diameter in inches.[^R0328]

# Related concepts

- [feed rate](/process_design_simulation/feed-rate.md)
- [surface feet per minute](/tooling_equipment/surface-feet-per-minute.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 188
