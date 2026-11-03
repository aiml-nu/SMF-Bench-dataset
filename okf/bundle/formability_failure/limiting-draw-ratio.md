---
type: Property
title: limiting draw ratio
description: The limiting draw ratio (LDR) is the largest blank-to-punch (or cup) diameter ratio that can be deep drawn into a defect-free cup without fracture, and is the standard drawability measure.
tags:
- deep drawing
- formability
- limiting draw ratio
- drawability
- anisotropy
- sheet metal
sources:
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0430
  resource: /references/R0430.md
  title: Review of warm forming of aluminum-magnesium alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limiting draw ratio (LDR) is the largest ratio of initial blank diameter to punch (or cup) diameter that can be drawn into a cup without fracture or defects. It is the standard deep-drawing formability measure and is used to rank the drawability of sheet alloys. [^R0412][^R0144][^R0327]

# Key facts

### Definition and measurement
- LDR is determined experimentally by drawing blanks of gradually increasing size under optimum blank holder pressure until the largest drawable blank is found. [^R0317]
- The standard criterion uses the largest blank diameter at which at least four of five specimens draw successfully. [^R0327]
- A higher LDR means a sheet can be drawn into taller cups in one draw without fracture. [^R0317]

### Influencing factors
- LDR increases with average normal anisotropy r_m and sheet thickness, especially at low values of these variables, but is insensitive to the r value. [^R0327]
- Drawability improves with low yield stress, high work hardening rate and high strain ratio R. [^R0144]
- LDR increases as punch profile radius increases up to about 8 times sheet thickness, die profile radius up to about 12 times thickness, and with increasing punch speed. [^R0327]
- LDR of 5083-O mostly increases with die temperature because flange deformation resistance decreases as temperature rises. [^R0430]
- LDR increases with die profile radius in warm deep drawing of aluminium sheet. [^R0430]
- A heated and lower strain rate hydromechanical stamp gave a significant increase in LDR for AlMg4.5Mn0.4. [^R0430]

### Typical values
- Recommended limiting draw ratio (blank diameter to cup diameter) is about 1.8 for aluminium, 1.9 for steel and 2.0 for stainless steel sheet. [^R0402]
- Average maximum reduction in deep drawing is about 50 percent. [^R0144]
- For extra deep drawing steel with a sheet-to-blank diameter ratio between 0.0008 and 0.0015, the limiting draw rate is at most 0.63 for first draw, 0.82 for second draw and 0.84 for third draw. [^R0402]

### Multi-stage drawing
- Cylindrical cups with height-to-diameter ratio from 0.75 to 1.5 are drawn in stages with reductions of 40 percent for the first draw, 25 percent for the second, 15 percent for the third and 10 percent for the fourth. [^R0402]
- Several drawing stages are needed when the blank drawability limit is exceeded, and heat treatment may restore formability between stages. [^R0402]

# Equations
- $\text{LDR}=\left(\frac{D_o}{D_p}\right)_{max}\cdot\eta$, where $D_o$ is the initial blank diameter, $D_p$ the punch diameter and $\eta$ a friction efficiency term. [^R0144]
- $\text{LDR}=\beta_{max}=\frac{D_{max}}{D_s}\approx\frac{D_{max}}{D_i}$, where $D_{max}$ is the largest drawable blank diameter, $D_s$ the punch diameter and $D_i$ the cup inner diameter. [^R0317]
- $\text{LDR}=D/d$, the ratio of maximum blank diameter $D$ to punch (cup) diameter $d$. [^R0327]
- $\text{LDR}=\frac{D_b}{d_c}$, where $D_b$ is the blank diameter and $d_c$ the cup diameter. [^R0402]
- $\text{LDR}=\frac{D_{max}}{d}$, where $D_{max}$ is the maximum blank diameter and $d$ the punch diameter. [^R0412]

# Practical guidance
- Use the recommended ratios of about 1.8 for aluminium, 1.9 for steel and 2.0 for stainless steel as starting limits. [^R0402]
- If the blank drawability limit is exceeded, plan several drawing stages, and consider heat treatment between stages to restore formability. [^R0402]
- Increase die temperature for aluminium alloys such as 5083-O, and consider larger die profile radii, to raise LDR. [^R0430]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [swift cup test](/testing_characterisation/swift-cup-test.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [multistage deep drawing](/process_design_simulation/multistage-deep-drawing.md)
- [heat treatment in deep drawing](/hardening_microstructure/heat-treatment-in-deep-drawing.md)
- [warm forming](/rate_temperature/warm-forming.md)

[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 41, 42
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 444, 445
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 59, 60, 61
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 65, 66, 98, 121
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 162
[^R0430]: Review of warm forming of aluminum-magnesium alloys (2008), p. 6, 7, 8, 9
