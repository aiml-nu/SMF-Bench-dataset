---
type: Phenomenon
title: friction heating
description: Heat generated at sliding contacts between tool and sheet or pin and disc, which conducts into the bodies and raises contact temperature over sliding time.
tags:
- friction
- heat generation
- sliding contact
- contact temperature
- spindle speed
- tool wear
sources:
- id: R0026
  resource: /references/R0026.md
  title: Wear Patterns and Laws of Wear - A Review
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Friction heating is the heat produced at sliding contacts, where most of the dissipated friction energy appears as heat and only a part is spent on wear. This heat conducts into the contacting bodies and raises the contact temperature as sliding continues. In sheet forming it arises at the tool-sheet interface and scales with relative sliding motion.

# Key facts

### Energy partition
- Most of the friction energy dissipated in sliding appears as heat, with part spent on wear; in the pin-on-disc example 90% of friction power goes to heat and 10% to wear [^R0026].

### Temperature behaviour
- In the pin example the contact temperature increases with sliding time, and the highest contact temperature occurred for the steel pin, which had the least abraded mass [^R0026].

### Dependence on sliding and speed
- Heat from sliding friction is directly proportional to the relative sliding motion between tool surface and workpiece [^R0492].
- Increasing spindle speed raises formability through local heating and reduced friction, but tool wear increases quickly and lubricants can burn [^R0492].
- Friction heating at the tool-sheet interface is minimised when the tool rolls over the surface, with spindle speed matched to feed [^R0492].

# Equations
- Pin heat conduction with heat loss to surroundings: $\frac{\partial T}{\partial \tau} = K \frac{\partial^2 T}{\partial y^2} - b(T - T_a)$, where $T$ is temperature, $\tau$ time, $y$ position in the pin, $K$ thermal diffusivity, $b$ heat transfer coefficient rate and $T_a$ room temperature [^R0026].
- Rolling condition relating feed rate to spindle speed: $v = \frac{\pi \omega r (1-\cos\phi)}{2}$, where $v$ is feed rate, $\omega$ spindle speed, $r$ tool radius and $\phi$ draw angle; the source writes this in a scaled form [^R0492].

# Practical guidance
- Match spindle speed to feed so the tool rolls over the surface, minimising friction heating at the tool-sheet interface [^R0492].
- Raising spindle speed improves formability through local heating, but watch tool wear and lubricant burn, which increase quickly [^R0492].

# Related concepts

- [pin-on-disc test](/testing_characterisation/pin-on-disc-test.md)
- [wear](/tribology/wear.md)
- [forming tool diameter](/tooling_equipment/forming-tool-diameter.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [draw angle](/formability_failure/draw-angle.md)

[^R0026]: Wear Patterns and Laws of Wear - A Review (2006), p. 23, 24, 26, 27
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 4, 8
