---
type: Property
title: bending angle
description: The angle a sheet is bent to, which in air bending sets springback and in the small plate bending test serves as the formability indicator.
tags:
- bending
- springback
- formability
- roll forming
- plate bending test
sources:
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0506
  resource: /references/R0506.md
  title: 'VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The bending angle is the angle to which a sheet is bent under load. In air bending it is one of the two independent parameters, with thickness, that determine springback [^R0397]. In roll forming it is the incremental angle formed at each pass, distributed across passes to reach the final section angle [^R0490]. In the small plate bending test it is the formability indicator, and VDA 238-100 defines three ways to determine it [^R0506].

# Key facts

### Springback and sheet bending
- Springback in air bending is predicted from thickness and bending angle as the two independent parameters [^R0397].

### Roll forming increments
- For a 90 degree U channel formed in 4 passes, example increments of 22.5 degrees per pass or 20 and 25 degree increments are used [^R0490].
- Example bend increments for a 90 degree section in six 15 degree passes give cumulative angles of 15, 30, 45, 60, 75 and 90 degrees [^R0490].

### Small plate bending test (VDA 238-100)
- A high bending angle is a key indicator of high material quality in the small plate bending test [^R0506].
- Manual measurement with a protractor after removing the specimen is allowed; it captures only plastic deformation [^R0506].
- A calculated bending angle based on crosshead movement includes both plastic and elastic deformation [^R0506].
- An optical bending angle measured by camera during loading includes both plastic and elastic deformation and can be recorded in parallel with force-displacement data [^R0506].

# Equations
None given in the source notes.

# Practical guidance
- Choose the measurement method according to what is needed: the protractor method isolates plastic deformation, while crosshead-based and optical methods include elastic deformation [^R0506].
- Distribute the total section angle across roll forming passes in equal or near-equal increments, for example 15 degrees each over six passes for 90 degrees [^R0490].

# Related concepts

- [springback](/springback_residual/springback.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [flower pattern](/process_design_simulation/flower-pattern.md)
- [bending sequence](/process_design_simulation/bending-sequence.md)
- [small plate bending test](/testing_characterisation/small-plate-bending-test.md)
- [springback residual](/springback_residual/springback-residual.md)
- [test fixture stiffness](/tooling_equipment/test-fixture-stiffness.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 68
[^R0490]: Roll Forming Handbook (2005), p. 145, 150, 152
[^R0506]: VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe) (2020), p. 6, 9, 14
