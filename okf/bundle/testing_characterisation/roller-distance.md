---
type: Property
title: roller distance
description: Support span between the rollers of the flexure fixture, set as a function of the target bending angle and specimen thickness.
tags: []
sources:
- id: R0506
  resource: /references/R0506.md
  title: 'VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Support span between the rollers of the flexure fixture, set as a function of the target bending angle and specimen thickness.

# Key facts

- The flexure kit must be positioned so rollers are parallel and centred below the die within a tolerance of plus or minus 0.05 mm.[^R0506]
- VDA 238-100 defines the roller distance as a function of the calculated target bending angle; for thicknesses up to 2.0 mm the roller distance is 2t plus 0.5 mm (t = specimen thickness before test) in the relevant setting.[^R0506]
- The specimen must be placed symmetrically on the rollers so the die acts at the midpoint of the support distance.[^R0506]

# Equations

- $d_{roller} = 2t + 0.5\,\mathrm{mm} \quad (t \le 2.0\,\mathrm{mm})$ — Roller distance for specimen thickness t up to 2.0 mm, as read from the VDA 238-100 setting figure; t is specimen thickness before test. Verify against the full standard.[^R0506]

# Related concepts

- [small plate bending test](/testing_characterisation/small-plate-bending-test.md)
- [bending angle](/springback_residual/bending-angle.md)
- [test fixture stiffness](/tooling_equipment/test-fixture-stiffness.md)
- [die radius](/tooling_equipment/die-radius.md)

[^R0506]: VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe) (2020), p. 11, 12
