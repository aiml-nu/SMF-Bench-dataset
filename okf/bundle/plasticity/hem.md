---
type: Operation
title: hem
description: A hem is a sheet edge folded back on itself to form a reinforcing lip, made in several ways depending on the desired open or closed profile.
tags:
- hem
- edge folding
- sheet metal
- roll forming
- brake forming
- springback
sources:
- id: R0175
  resource: /references/R0175.md
  title: 'Automotive Welding: Sheetmetal Guide'
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A hem is formed by folding a sheet edge back on itself to create a lip, which serves as reinforcement. Hems can be open, teardrop-shaped, or closed, and the forming method depends on the profile required. Straight hems are commonly made in a press brake by over-bending and then closing the fold.

# Key facts

### Forming methods
- A straight-edge hem is made by bending the lip past 90 degrees, reopening the brake, inserting the lip, and closing the brake to complete the fold [^R0175]
- A hem made with a bead roller is typically a three-step progressive die process and usually needs hammer finishing [^R0175]
- A 180 degree hem can be formed by roll forming, where the roll gap is set to about twice the material thickness [^R0490]

### Geometry
- Hemming can be done with zero inside radius for some materials, but avoiding a zero radius is suggested even if the material does not crack [^R0490]
- A small teardrop shape in the hem is recommended [^R0490]
- Hem flange length should be at least 4 times the thickness [^R0180]
- Open hems need an inside diameter of at least 1 times the thickness [^R0180]

### Defects and issues
- If the roll gap exceeds twice the thickness, the hem stays open [^R0490]
- If strip thickness or roll pressure increases, the edge can elongate and camber or wave [^R0490]
- Closed hems may cause paint or material compatibility problems and can increase springback risk [^R0180]
- Open and teardrop hems are easier to make than closed hems [^R0180]

# Practical guidance
- Prefer a teardrop hem shape over a fully closed hem to avoid an open hem result and reduce coating and springback problems [^R0490][^R0180]
- Keep the roll gap near twice the material thickness when roll forming a 180 degree hem [^R0490]
- Avoid zero inside radius where possible, even if the material does not crack [^R0490]

# Related concepts

- [brake forming](/tooling_equipment/brake-forming.md)
- [bead rolling](/tooling_equipment/bead-rolling.md)
- [springback](/springback_residual/springback.md)
- [grooving scoring](/formability_failure/grooving-scoring.md)
- [bend radius](/springback_residual/bend-radius.md)

[^R0175]: Automotive Welding: Sheetmetal Guide (), p. 6, 7
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 13, 29
[^R0490]: Roll Forming Handbook (2005), p. 62
