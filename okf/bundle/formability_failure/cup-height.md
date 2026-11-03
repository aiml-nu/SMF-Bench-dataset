---
type: Property
title: cup height
description: Cup height is the final height of a drawn cylindrical cup, estimated from blank volume and limited by the achievable height-to-diameter ratio in a single draw.
tags:
- deep drawing
- cup height
- blank diameter
- height-to-diameter ratio
- sheet metal forming
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cup height is the final height of a drawn cylindrical cup. It is estimated by equating the blank volume to the volume of the base plus the wall, assuming constant wall thickness. The maximum achievable ratio of cup height to cup diameter in a single deep draw depends on the flange-to-cup diameter ratio and the sheet-to-blank thickness ratio.

# Key facts
- Cup height is set mainly by the blank diameter, estimated by equating blank volume to base plus wall volume with constant thickness [^R0565]
- For a drawing ratio near 2.2 the cup height is nearly twice the wall radius, so the height-to-diameter ratio is just under unity in a single draw [^R0565]
- The thinnest wall region is near the base at the punch corner; the top of the cup may be thicker than the blank [^R0565]

### Height-to-diameter limits
- Flange-to-cup diameter ratio below 1.1 with thickness-to-blank diameter ratio of 0.002 to 0.005: cup height to diameter ratio should be at most 0.60 [^R0402]
- Flange-to-cup diameter ratio of 1.5 to 1.8 with thickness-to-blank diameter ratio above 0.015: cup height to diameter ratio should be at most 0.56 [^R0402]
- The two limits above are given for different flange ratio and thickness ranges; they are not stated to be contradictory but apply to different conditions [^R0402]

# Equations
- Approximate cup height: $h \approx \frac{r_i}{2}\left[\left(\frac{R_o}{r_i}\right)^2-1\right]$, where $h$ is cup height, $r_i$ is cup wall radius, and $R_o$ is blank radius [^R0565]

# Practical guidance
- Keep the cup height to diameter ratio at or below about 0.60 when the flange to cup diameter ratio is below 1.1 and the thickness to blank diameter ratio is 0.002 to 0.005 [^R0402]
- Keep the cup height to diameter ratio at or below about 0.56 when the flange to cup diameter ratio is 1.5 to 1.8 and the thickness to blank diameter ratio is above 0.015 [^R0402]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [wall thinning](/quality_defects/wall-thinning.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 65
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
