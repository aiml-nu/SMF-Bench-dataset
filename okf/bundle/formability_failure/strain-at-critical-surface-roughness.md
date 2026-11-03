---
type: Property
title: strain at critical surface roughness
description: The major strain at which surface roughness height begins to grow explosively just before necking, proposed as a practical forming limit.
tags:
- forming limit
- surface roughness
- necking
- major strain
- sheet metal
- instability
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain at critical surface roughness is the major strain at which surface roughness height begins to grow explosively, shortly before necking. It is proposed as a practical forming limit because stretching beyond this point is unstable. The roughening appears as waviness that quickly develops into valleys that fracture with little additional stretch. [^R0456][^R0455]

# Key facts
- A pronounced surface roughening appears immediately before the onset of necking and is proposed as the practical forming limit because beyond it additional stretching is unstable. [^R0456]
- Visible waviness in the surface profile appears just before necking, and this stage is taken as the practical forming limit because further stretching is unstable. [^R0455]
- The waviness that begins to form before necking grows rapidly into valleys that fracture with little additional stretch. [^R0456]
- Roughness height R initially grows in proportion to major strain Ex, then grows explosively once Ex exceeds a critical value. [^R0456]
- Surface roughness height R initially grows in proportion to major strain, then begins to grow explosively once a critical value is exceeded; after this, local thinning is so rapid that pressing becomes unstable. [^R0455]

# Equations
- $R \propto \varepsilon_x$ for $\varepsilon_x$ below the critical value, where $R$ is surface roughness height and $\varepsilon_x$ is major strain. [^R0456][^R0455]
- Explosive growth of $R$ begins when $\varepsilon_x$ exceeds the critical value $\varepsilon_{x,crit}$, where $\varepsilon_{x,crit}$ is the strain at critical surface roughness. [^R0456][^R0455]

# Practical guidance
- Use the onset of explosive roughness growth, just before necking, as the practical forming limit, since further stretching beyond it is unstable. [^R0456][^R0455]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [necking](/formability_failure/necking.md)
- [surface roughening](/formability_failure/surface-roughening.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [fracture](/formability_failure/fracture.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 318, 319, 320
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 319, 320, 333
