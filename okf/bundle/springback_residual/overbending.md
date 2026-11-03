---
type: Operation
title: overbending
description: Overbending is deliberately bending a section past its target angle so that springback brings it to the required final angle.
tags:
- springback
- bending
- roll forming
- compensation
- sheet metal
sources:
- id: R0092
  resource: /references/R0092.md
  title: Springback compensation for spring steels
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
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
Overbending means bending a section beyond the target angle so that elastic recovery (springback) brings the part to the required final angle. It is applied either as a constant arc or constant radius over successive passes. It is only possible for open cross-sections, since a closed section cannot be overbent [^R0491].

# Key facts

### Amount and distribution
- Overbending is needed to compensate springback [^R0092][^R0490].
- To obtain the specified angle, the section must be overbent by approximately the same degree as the springback [^R0490].
- Overbending angles are traditionally chosen from experience and bending tables for each steel grade [^R0092].
- A 25 degree overbend cannot be made in narrow sections because the legs will touch each other, so overbending must be distributed over several passes [^R0490].
- With constant radius forming over 10 passes, each pass overbends by the total required angle divided by the number of passes (e.g. 25 degrees / 10 = 2.5 degrees per pass) [^R0490].
- Constant arc forming with overbending at each pass requires less total overbend at the last pass than constant arc forming alone, since only a fraction of the total overbend is needed at the last pass [^R0490].

### Springback influences
- Springback increases with higher yield and tensile strength, lower elastic modulus, larger r:t ratio, larger roll gap between male and female rolls, and small bending angles [^R0490].
- Because springback varies from coil to coil, the degree of overbending should be adjustable [^R0490].

### Radius and flare
- Overbend radius should be smaller than the finished radius, since bending through an overbend reduces the bend radius [^R0490].
- Overbending slightly before the last pass and bending back at the last pass usually reduces flare [^R0490].
- Preforming bends slightly larger than the final radius and reducing the radius in the last pass(es) is a recommended technique [^R0490].
- The section may be re-formed after overbending to reach the final shape [^R0491].

### Tooling
- Side-rolls designed for a maximum 10 degree overbend may form only 5 degrees when partially engaged, creating problems; special hinged overbend rolls that tilt about the bend line avoid this [^R0490].

### Air bending example (90 degrees)
- To obtain a final 90 degree angle, a bend may be made to about 88 degrees so that roughly 2 degrees of rebound reach 90 degrees [^R0248].
- Tooling with a slightly sharper angle, such as 85 or 88 degrees, is standard practice for air bending a 90 degree angle to allow for overbending [^R0248].

# Practical guidance
- Choose the overbend from experience and bending tables for the steel grade, and make it adjustable for coil-to-coil variation [^R0092][^R0490].
- Distribute large overbends over several passes when legs would otherwise collide [^R0490].
- Overbend slightly before the last pass and bend back at the last pass to reduce flare [^R0490].
- Use hinged overbend rolls where side-rolls would only partially reach the required overbend [^R0490].

# Related concepts

- [springback](/springback_residual/springback.md)
- [air bending](/tooling_equipment/air-bending.md)
- [constant radius forming](/process_design_simulation/constant-radius-forming.md)
- [side-roll](/tooling_equipment/side-roll.md)
- [flare](/springback_residual/flare.md)
- [false bend](/plasticity/false-bend.md)
- [constant arc length bending](/springback_residual/constant-arc-length-bending.md)
- [bend radius](/springback_residual/bend-radius.md)

[^R0092]: Springback compensation for spring steels (2024), p. 1
[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 19, 22
[^R0490]: Roll Forming Handbook (2005), p. 71, 109, 112, 135, 136, 143
[^R0491]: Roll Forming Handbook (2005), p. 63
