---
type: Property
title: grinding speed and feed
description: Surface speed and feed rate selection for grinding depending on material, wheel and machine.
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

Surface speed and feed rate selection for grinding depending on material, wheel and machine.

# Key facts

- High surface speeds give finer finishes while slower speeds suit heavier stock removal; harder materials need slower feeds.[^R0328]
- Mild steel is typically ground at 3,000-6,000 FPM with a feed of 0.001-0.003 inch per revolution; hardened steel with CBN or diamond at 2,000-4,000 FPM.[^R0328]
- Wheel RPM equals surface speed in FPM times 12 divided by wheel diameter in inches.[^R0328]

# Equations

- $N = \frac{V \times 12}{\pi D}$ — Wheel rotational speed N in RPM from surface speed V in FPM and wheel diameter D in inches (the text gives V x 12 over diameter, with pi implied by the circumference relation).[^R0328]

# Related concepts

- [grinding wheel](/tooling_equipment/grinding-wheel.md)
- [coolant](/tooling_equipment/coolant.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 82, 83
