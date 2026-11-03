---
type: Property
title: sheet thickness tolerance
description: The permitted variation in delivered sheet thickness, set by the governing material standard and combined with any post-process thickness changes.
tags:
- sheet thickness
- tolerance
- standards
- gauge
- coating thickness
- quality control
sources:
- id: R0231
  resource: /references/R0231.md
  title: 'Sheet Metal Gauge Chart: Complete Steel, Stainless & Aluminum Guide'
- id: R0236
  resource: /references/R0236.md
  title: 'Sheet Metal Thickness Gauge Charts: A No-Nonsense Guide for Engineers'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet thickness tolerance is the permitted deviation of delivered sheet thickness from its nominal value. The allowed deviation is set by the governing standard (such as ASTM, JIS, EN or GB/T) and varies with width and gauge. Thickness changes added by finishing processes must also be accounted for, because they can push a part out of specification even when the sheet itself is within tolerance.

# Key facts

### Permitted deviation
- ASTM A480 permits a thickness tolerance of ±0.13 mm (±0.005 inch) for 48-inch-wide 16-gauge 304 stainless, so delivered thickness from 1.46 to 1.72 mm is acceptable for a 1.59 mm nominal. [^R0231]
- Every gauge has its own tolerance range, and professional manufacturers work from both nominal thickness and tolerance. [^R0236]

### Standards comparison
- Standards compared include ASTM A480 (stainless flat products), ASTM A653 (galvanized), ASTM A635 (hot-rolled carbon), JIS G3302/G4304, EN 10088/EN 10346, and GB/T 3280/GB/T 2518. [^R0231]
- GB/T tolerances can differ from ASTM by up to 0.05 mm in the 1.0 to 2.0 mm thickness range, enough to affect fit-up and welding. [^R0231]

### Post-process thickness changes
- A sheet specified at ±0.1 mm tolerance that then receives a 0.05 mm finish can end up out of specification, so process thickness additions must be accounted for. [^R0236]
- Anodizing, painting, or plating add or remove thickness and should be included in the thickness budget. [^R0236]

# Practical guidance
- Include anodizing, painting, or plating thickness changes in the thickness budget. [^R0236]
- Check the governing standard's tolerance when parts from different standards must fit or be welded together, since tolerances can differ by up to 0.05 mm in the 1.0 to 2.0 mm range. [^R0231]

# Related concepts

- [sheet metal gauge](/testing_characterisation/sheet-metal-gauge.md)
- [measurement by calipers and micrometer](/testing_characterisation/measurement-by-calipers-and-micrometer.md)
- [mill test certificate](/testing_characterisation/mill-test-certificate.md)
- [surface coating thickness](/quality_defects/surface-coating-thickness.md)

[^R0231]: Sheet Metal Gauge Chart: Complete Steel, Stainless & Aluminum Guide (2026), p. 14, 15, 21
[^R0236]: Sheet Metal Thickness Gauge Charts: A No-Nonsense Guide for Engineers (2025), p. 25, 26, 27
