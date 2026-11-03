---
type: Defect
title: thinning
description: Local reduction of sheet or tube wall thickness during forming, which can precede tearing and cracking and is controlled by strain path, friction, process design and tool geometry.
tags:
- thinning
- formability
- incremental forming
- deep drawing
- hydroforming
- failure
aliases:
- sheet thinning
sources:
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0140
  resource: /references/R0140.md
  title: Analysis of the risk of galling in sheet metal stamping dies with drawbeads
- id: R0155
  resource: /references/R0155.md
  title: Virtual Die Tryout of Miniature Stamping Parts
- id: R0217
  resource: /references/R0217.md
  title: 'Metal Shaping for Beginners: Shrinking Sheet Metal'
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0429
  resource: /references/R0429.md
  title: Superplastic Forming 40 Years and Still Growing
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0479
  resource: /references/R0479.md
  title: 'Rubber-Pad Forming and Hydroforming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet thinning is the local reduction of sheet (or tube wall) thickness during forming. It is most severe where the material is stretched the most, and it is most significant for equal biaxial stretching [^R0132][^R0404]. Excessive thinning is a precursor to tearing, necking and fracture [^R0405][^R0406][^R0536].

# Key facts

### Strain path and stress state
- Thinning occurs for strain paths with beta greater than -1 and is most significant in equal biaxial stretching, where thickness strain is -2 eps1 [^R0132].
- Thinning relates to the principal strains under a constant-volume assumption, found along lines of constant thickness at 45 degrees in the strain plane [^R0321].
- Thinning occurs because meridional stress times thickness is approximately constant in the plastic zone, so thickness reduces as meridional stress rises [^R0445].
- Bending over the tool corner adds meridional stress, causing additional localised thinning at the transition between inclined wall and corner radius [^R0445].
- Thinning and necking increase with plastic anisotropy and with tension or mandrel restraint of sagging [^R0486].

### Locations
- In conical cup drawing, thickness reduction is largest in bending regions B and D, and the cup rim thickens toward the edge [^R0406].
- In deep drawing, the die radius is the most critical region for thinning and cracking [^R0475][^R0479].
- In a cross-shaped deep drawn part, the most critical point for thinning and cracking was located at the die radius [^R0475].
- In incremental forming, thinning is greatest at the corner radius, at the wall-corner transition where cracks start [^R0445][^R0405].
- In tube hydroforming, severe thinning is typically localised in the centre of the expansion region [^R0406].
- In a fender panel formed by stretching on an english wheel, a 35 thousandths inch panel thinned to 28 thousandths at its most stretched point, a loss of 7 thousandths of an inch [^R0217].
- In a miniature ball bearing retainer, a thinner area occurs at the circular stress relief between each finger and the ball cage in the finished-form stage [^R0155].

### Effect of process variables
- In incremental forming, thinning increases with wall angle; material fracture at greater wall angles is caused by thinning [^R0405].
- Increasing punch friction coefficient reduces thinning in regions A and B; increasing blank holder friction coefficient increases thinning [^R0406].
- Reducing sheet thickness reduces thinning in region B when the maximum pressure is below about 20 MPa [^R0406].
- Thinning is reduced in rubber-pad and fluid forming because of uniform hydrostatic pressure [^R0479].
- Over-clamping the blank in shallow drawing causes thinning or even tearing because the metal cannot flow [^R0479].
- Axial feeding reduces thinning in tube bending, while multiple severe bends make axial feeding in the centre of a tube nearly impossible [^R0499].
- Pre-stretching gives more homogeneous thinning than double-sided incremental forming [^R0405].
- Thinning in ISF can be avoided by applying auxiliary ultrasonic or heating fields [^R0405].
- Drawbead-controlled forming halved thinning from 20% to 10%, and evolutionary run-off radii reduced it further to 8% [^R0321].
- Excessive thinning from over-restrictive drawbeads can cause fracture at the top of the component where thickness reduction is largest [^R0140].
- In a blank shape optimisation, the thinning ratio of the thinnest element was reduced from 50% to 20% without wrinkling [^R0406].

### Limits and guidelines
- A thickness reduction limit of 20%-30% is commonly used as a formability guideline for automotive stainless steel components [^R0140].
- Stamping simulations limited maximum thinning to about 20% to avoid excessive thinning [^R0536].
- In expansion of a circular section to a box section, high strength steel tubes thinned by roughly 10-15% at maximum [^R0499].
- Localised thinning in superplastic forming occurs where local geometry creates more superplastic strain than the rest of the sheet can accommodate, and may be unacceptable [^R0429].
- Rapid thickness change in the 6 mm domes under the punch caused early damage in the Erichsen test [^R0404].

### Process-specific roles
- In incremental sheet forming (SPIF), deformation is obtained by reducing sheet thickness, whereas stamping features localised thinning [^R0536].
- Thinning and major strain detect skid lines accurately at lower blank holder forces but not at higher ones [^R0518].
- Hybrid incremental stretch drawing was proposed to minimise thinning and improve thickness distribution [^R0358].
- In a hybrid process, thinning is reduced by hybrid forming and two-point support [^R0405].

# Equations
- $\Delta t = t_0\left(\exp(-\varepsilon_1-\varepsilon_2)-1\right)$, where $\Delta t$ is the thickness change, $t_0$ is the initial thickness, and $\varepsilon_1$, $\varepsilon_2$ are the principal strains [^R0321].
- $\sigma_\phi\, t = \text{const}$, where $\sigma_\phi$ is the meridional stress and $t$ is the current thickness in the deforming zone [^R0445].

# Practical guidance
- Limit thickness reduction to about 20%-30% for stainless automotive parts [^R0140][^R0536].
- Use axial feeding to reduce thinning in tube bending [^R0499].
- Use pre-stretching or a blank shape adjustment to make thinning more homogeneous [^R0405][^R0406].
- Avoid over-clamping and over-restrictive drawbeads that cause thinning or fracture [^R0479][^R0140].

# Related concepts

- [necking](/formability_failure/necking.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [formability](/formability_failure/formability.md)
- [fracture](/formability_failure/fracture.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [wall angle](/formability_failure/wall-angle.md)
- [hybrid incremental forming](/process_design_simulation/hybrid-incremental-forming.md)
- [tube hydroforming](/tooling_equipment/tube-hydroforming.md)
- [thickness strain](/formability_failure/thickness-strain.md)
- [equal biaxial stretching](/formability_failure/equal-biaxial-stretching.md)
- [drawbead](/tooling_equipment/drawbead.md)

[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 10
[^R0140]: Analysis of the risk of galling in sheet metal stamping dies with drawbeads (2020), p. 4
[^R0155]: Virtual Die Tryout of Miniature Stamping Parts (2003), p. 2, 6
[^R0217]: Metal Shaping for Beginners: Shrinking Sheet Metal (), p. 1
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 14, 19
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 14
[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 9
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 26, 29, 259, 274, 279, 281
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 28, 29, 30, 86, 91, 92
[^R0429]: Superplastic Forming 40 Years and Still Growing (2007), p. 11
[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 9, 10
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 10
[^R0479]: Rubber-Pad Forming and Hydroforming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 1, 3
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 53
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 2, 13, 16
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 2, 5
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 9, 12
