---
type: Property
title: forming speed
description: Forming speed is the tool or line speed at which sheet metal is formed, and it is limited by material strength, ductility, forming severity and the need for auxiliary operations.
tags:
- forming speed
- roll forming
- strain rate
- ductility
- stainless steel
- nickel alloys
sources:
- id: R0142
  resource: /references/R0142.md
  title: Digital Sheet Metal Forming (Figur overview slides)
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forming speed is the rate at which the tool or material moves during sheet metal forming, such as the line speed in contour roll forming or the tool travel speed on a Figur G15 machine. Suitable speed depends on material strength, thickness and ductility, and on the forming severity. Some metals, such as nickel and cobalt alloys, show a critical speed above which ductility falls sharply.

# Key facts

### Typical and extreme speeds
- The most widely used roll forming speeds are 25 to 30 m/min, with speeds from 0.5 to 245 m/min possible as extremes [^R0481]
- The Figur G15 forming speed is 1 m/s [^R0142]
- Slide speeds in shearing, deep drawing and press-brake bending are typically 9 to 15 m/min (30 to 50 ft/min) because of strain-rate sensitivity and friction [^R0415]

### Material and speed limits
- Speed must be reduced for metals with higher yield strength [^R0481]
- Changing from carbon steel to stainless steel usually requires a 10 to 25% speed decrease, mainly to prevent roll galling [^R0481]
- Titanium complex shapes may need speeds near 0.5 m/min [^R0481]
- Low-strength thin metal with mild forming can run at high speed, up to 245 m/min, but needs more stations [^R0481]

### Ductility and critical speed
- Each metal has a critical forming speed; ductility increases up to this speed and then falls sharply at higher speeds [^R0415]
- The plateau of maximum ductility is broad for most nickel and cobalt alloys [^R0415]
- Nickel and cobalt alloys are run slowly, as their ductility drops sharply above the critical speed [^R0415]

### Auxiliary operations
- High forming speed usually precludes auxiliary operations such as punching, notching or welding [^R0481]

# Practical guidance
- Reduce speed for higher yield strength metals and when changing from carbon steel to stainless steel (typically 10 to 25%) to prevent roll galling [^R0481]
- Use very low speeds, near 0.5 m/min, for titanium complex shapes [^R0481]
- Run nickel and cobalt alloys slowly, staying at or below the critical speed [^R0415]
- Avoid high speeds where punching, notching or welding are required [^R0481]

# Related concepts

- [digital sheet forming](/process_design_simulation/digital-sheet-forming.md)
- [formability](/formability_failure/formability.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [contour roll forming](/tooling_equipment/contour-roll-forming.md)
- [galling](/tribology/galling.md)
- [lubrication in roll forming](/tribology/lubrication-in-roll-forming.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0142]: Digital Sheet Metal Forming (Figur overview slides) (2022), p. 5
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 5, 6
[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 2
