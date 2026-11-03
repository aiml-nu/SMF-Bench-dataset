---
type: Practice
title: burr direction
description: The side of a cut edge on which the burr forms, which is usually downward and can be controlled by punch placement and part orientation.
tags:
- burr
- punching
- edge quality
- blanking
- nesting
- scrap
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0548
  resource: /references/R0548.md
  title: 'Lec 18 : Sheet metal forming: Stock Layout-Nesting'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Burr direction is the side of a cut edge on which the burr forms. Punched burrs are usually directed downward. Specifying the burr side can constrain how parts are nested and can raise scrap.

# Key facts
### Orientation
- Burrs are usually directed downward, and the punch is usually placed above with the die underneath so the slug falls away without damaging rolls or dies [^R0491][^R0491]
- Burrs form on the punch side of the blank and on the die side of the hole or skeleton [^R0548]

### Controlling burr-free surfaces
- To keep shelf surfaces burr free, legs must be formed downward so the punch enters from the top [^R0491]
- Burr can alternatively be squeezed back flat to the surface during roll forming [^R0491]

### Influences
- Dull cutting edges on soft metal produce higher burrs [^R0548]

### Layout impact
- If burr side is specified, nesting is constrained [^R0548]

# Practical guidance
- Choose punch placement and leg orientation so that critical surfaces stay burr free [^R0491]
- Keep cutting edges sharp when punching soft metal to limit burr height [^R0548]
- Weigh the nesting restriction and added scrap before specifying a burr side [^R0548]

# Related concepts

- [punching](/tooling_equipment/punching.md)
- [nesting](/process_design_simulation/nesting.md)
- [scrap](/economics_sustainability/scrap.md)

[^R0491]: Roll Forming Handbook (2005), p. 73
[^R0548]: Lec 18 : Sheet metal forming: Stock Layout-Nesting (2025), p. 7, 8
