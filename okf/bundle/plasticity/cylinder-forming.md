---
type: Operation
title: cylinder forming
description: Forming a closed cylinder on a slip roll from a flat sheet blank sized to the circumference, using two half passes with the workpiece turned around.
tags:
- slip roll
- cylinder forming
- sheet metal
- blank length
- rolling
- trial and error
sources:
- id: R0156
  resource: /references/R0156.md
  title: '12" Slip Roll Instructions (Item #14041)'
- id: R0158
  resource: /references/R0158.md
  title: '24" Slip Roll Instructions (Item #20254)'
- id: R0264
  resource: /references/R0264.md
  title: Model T25688 24" Slip Roll Owner's Manual
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cylinder forming on a slip roll rolls a flat sheet into a closed cylinder. The blank length is set equal to the circumference of the desired diameter. The sheet is formed in two half passes, with the workpiece turned around between passes so the ends meet. Radius is typically found by trial and error.

# Key facts

### Blank length and diameter
- The required blank length equals the circumference of the desired cylinder, calculated as pi times the diameter, with pi taken as approximately 3.142 [^R0264] or 3.14 in the manual [^R0156][^R0158].
- Example: for a 6 inch diameter cylinder the blank length is about 18.852 inch [^R0264].

### Diameter selection
- Radius is set by trial and error, so scrap pieces of the same material and size should be used first [^R0264].
- Err on the side of too large a radius, because a radius is easy to decrease but hard to increase [^R0264].
- Start with a diameter that is too large: an oversize diameter can be re-rolled smaller, whereas a diameter formed too small cannot be corrected and the part must be scrapped [^R0156][^R0158].

### Two-pass forming
- Forming is done in two passes: first one end is rolled to half a cylinder, then the piece is turned around and the opposite end is rolled to complete the cylinder [^R0156][^R0264].
- After the first pass the workpiece is rotated 180 degrees and the curved end is re-fed so the cylinder closes [^R0264].

### Closing the gap
- If the cylinder ends do not meet, the rear roller is raised slightly and equally at both ends, then the cylinder is passed through again [^R0264][^R0158].
- If the ends overlap, the cylinder must be removed and the radius increased by hand, or the part scrapped [^R0264].

# Equations
- $C = \pi D$, where $C$ is the required blank length (circumference) and $D$ is the desired cylinder diameter; $\pi \approx 3.142$ [^R0264].
- $C = 3.14 \times D$, where $C$ is the required blank length (circumference) and $D$ is the desired cylinder diameter; 3.14 is used as pi in the manual [^R0156][^R0158].

# Practical guidance
- Calculate the blank length from the desired diameter before forming [^R0156][^R0158].
- Test the radius on scrap pieces of the same material and size first [^R0264].
- Choose a diameter slightly too large, since it can be reduced later but not enlarged [^R0156][^R0158][^R0264].
- If the ends do not meet, raise the rear roller equally at both ends and roll again [^R0264][^R0158].

# Related concepts

- [slip roll](/tooling_equipment/slip-roll.md)
- [rear roll radius setting](/plasticity/rear-roller-radius-setting.md)
- [springback](/springback_residual/springback.md)
- [springback residual](/springback_residual/springback-residual.md)
- [radius bend](/process_design_simulation/radius-bend.md)
- [rear roller](/tooling_equipment/rear-roller.md)

[^R0156]: 12" Slip Roll Instructions (Item #14041) (), p. 3
[^R0158]: 24" Slip Roll Instructions (Item #20254) (), p. 5
[^R0264]: Model T25688 24" Slip Roll Owner's Manual (2013), p. 15, 16, 17, 18, 19
