---
type: Property
title: length tolerance
description: Length tolerance is the accuracy with which cut product length is held in roll forming, affected by length sensing, press timing, strip speed variation and roll speed differences.
tags:
- roll forming
- length tolerance
- cut length
- encoder
- press timing
- strip speed
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Length tolerance describes how accurately the cut length of a roll formed product is held. It is influenced by the measuring, accelerating and press systems, by length sensing devices, and by variations in strip speed. It is also affected by speed differences between driven roll surfaces and by operator setup.

# Key facts

### Length sensing and measuring
- Worn encoder wheels make products shorter, while dirt or pick-up on the wheel makes products longer [^R0491]

### Press and drive timing
- Mechanical presses that do not stop at top dead center can cause length errors [^R0491]
- Worn clutch or brake lining can cause length errors [^R0491]
- Setting strokes per minute above the recommended maximum prevents the system from keeping up with demand [^R0491]

### Strip speed variation
- Worn or incorrectly set uncoiler brakes change strip speed at each revolution [^R0491]
- Uneven lubricant application causes fluctuating line speed [^R0491]
- A large speed difference between driven top and bottom roll surfaces can increase length tolerance by 8 to 10 times [^R0490]

### Profile depth effect
- Changing from a shallow to a deeper profile on the same coil and equipment increased length tolerance from plus or minus 0.125 in. (3 mm) to plus or minus 1.5 to 2 in. (40 to 50 mm) [^R0490]

# Equations
- $\Delta L$ = length error of the cut product (in., mm), with a length tolerance band of $\pm 0.125$ in. (3 mm) for the shallow profile and $\pm 1.5$ to $2$ in. (40 to 50 mm) for the deeper profile reported in the notes

# Practical guidance
- Keep length sensing encoder wheels clean and replace worn wheels to avoid systematic length errors [^R0491]
- Ensure the press stops at top dead center and that clutch and brake linings are maintained [^R0491]
- Do not set strokes per minute above the recommended maximum [^R0491]
- Maintain uncoiler brakes and apply lubricant evenly to keep strip speed constant [^R0491]
- Minimize speed difference between driven top and bottom roll surfaces [^R0490]

# Related concepts

- [cross-sectional tolerance](/quality_defects/cross-sectional-tolerance.md)
- [roll forming mill](/tooling_equipment/roll-forming-mill.md)

[^R0490]: Roll Forming Handbook (2005), p. 60
[^R0491]: Roll Forming Handbook (2005), p. 127, 128
