---
type: Property
title: number of passes
description: The number of roll forming stations (roll pairs) needed to form a section within tolerance, governed by material, shape, and tolerance factors.
tags:
- roll forming
- passes
- stations
- tooling
- sheet metal
- forming design
sources:
- id: R0220
  resource: /references/R0220.md
  title: English Wheel EWHD-80 (S2254) Operation Manual
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The number of passes is the count of roll pairs or forming stations needed to form a section within tolerance. It governs product quality, tooling cost and strain. Tight curves and full radii require multiple passes because a tight bend cannot be made in one pass. The count depends on material properties, shape complexity and tolerance.

# Key facts

### Consequences of pass count
- Too few passes form inferior products due to unacceptable stresses in the metal, while too many passes are prohibitively expensive. [^R0490]
- Having less than the optimum number may cause roll rework, high scrap or discarded rolls. [^R0490]

### Shape and tolerance
- Greater section depth, tighter tolerances and more complex bends generally require more passes. [^R0490]
- A 90 degree lip may be formed in three consecutive passes at 30, 60 and 90 degrees, or in two passes up to 60 degrees with the last 30 degree bend in the last pass. [^R0490]
- Tighter curves and full radii need more passes; a tight bend cannot be made in one pass. [^R0220]
- A loose pinch may need more passes to form the metal but gives more accuracy. [^R0220]
- Passes must increase as material thickness increases, shape tolerance tightens, or complexity grows. [^R0481]

### Material
- Thicker material usually needs fewer passes provided the mill is strong enough, because thickness does not limit elongation and thick material is less prone to waviness under compression. [^R0490]
- If the mill is not strong enough, thinner material can need fewer passes than thick material, so the mill capacity must be checked. [^R0490]
- Higher yield strength, low elongation, tight tolerance, and deep or hidden sections increase the number of passes required, while shallow and open sections decrease it. [^R0490]

### Holes, edges and strip form
- Precut strips usually need two or three extra passes compared with continuous strip, to minimize abrupt forming at the leading and trailing ends. [^R0490]
- Holes close to edges, in elements under tension, can require 30, 50 or 80 percent more passes in extreme cases; holes at the centre of the web have little influence. [^R0490]
- Wire webs or sections slit to the edges require fewer passes because their edges are not constrained and high stresses do not develop. [^R0490]

### Equipment and layout
- Larger shaft diameter and shorter horizontal distance between stands reduce or change pass requirements, while small shafts require more passes. [^R0490]

### Determination method
- The number of passes is not governed by exact rules; experienced designers rely on experience, and computer systems can only recommend or check the count. [^R0490]
- Simple shapes use a forming angle of 1 to 2 degrees as a rule of thumb, with passes estimated from bend height times cotangent of forming angle divided by station center distance. [^R0481]

# Equations
- Minimum forming length for a single bend: $L = h\cot(\theta_f)$, where $h$ is the desired section height and $\theta_f$ the forming angle. Passes equal $L$ divided by station center distance. [^R0481]
- Empirical estimate (imperial units): $n=\left[3.16h^{0.8}+\frac{0.05}{t^{0.87}}+\frac{\alpha}{90}\right]\left[\frac{Y^{2.1}}{40U}\right]^{0.15}s(1+0.5z)+e+f+5zs$, where $h$ is section height, $t$ thickness, $\alpha$ total bend angle, $Y$ yield strength, $U$ ultimate tensile strength, $s$ shape factor, $z$ hole/notch factor, $e$ extra passes and $f$ tolerance factor. The metric form uses 0.237h^0.8, 0.834/t^0.87 and 0.003U. [^R0490]
- Edge stress between passes: $\sigma=\frac{e^2 \times E \times (1-\cos(\alpha))}{l^2}$, where $\sigma$ is stress, $e$ leg height, $E$ modulus of elasticity, $l$ bending length and $\alpha$ bending angle. Used to limit edge stress when calculating pass count. [^R0490]
- Simple straight-line layout: $\tan\alpha=\frac{p}{c}$, where $p$ is the offset distance from strip edge to finished edge, $c$ the distance from first to last pass and $\alpha$ the forming angle (about 1.5 degrees in the example). [^R0490]

# Practical guidance
- Check mill capacity before reducing pass count for thick material. [^R0490]
- Add two or three extra passes for precut strip compared with continuous strip. [^R0490]
- Allow additional passes for holes close to edges in tension elements. [^R0490]
- Use experienced judgment; use computer systems to recommend or check pass count. [^R0490]

# Related concepts

- [english wheel](/tooling_equipment/english-wheel.md)
- [blank pinch clearance](/tooling_equipment/pinch-clearance.md)
- [tracking pattern](/tooling_equipment/tracking-pattern.md)
- [roll station](/tooling_equipment/roll-station.md)
- [forming angle](/process_design_simulation/forming-angle.md)
- [flower design](/process_design_simulation/flower-design.md)
- [roll forming](/tooling_equipment/roll-forming.md)
- [section depth](/process_design_simulation/section-depth.md)
- [tolerance](/quality_defects/tolerance.md)
- [roll design](/tooling_equipment/roll-design.md)
- [flower diagram](/process_design_simulation/flower-diagram.md)
- [springback](/springback_residual/springback.md)

[^R0220]: English Wheel EWHD-80 (S2254) Operation Manual (2021), p. 11, 18
[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 6
[^R0490]: Roll Forming Handbook (2005), p. 52, 53, 54, 59, 115, 116, 117, 119
