---
type: Property
title: limiting drawing ratio
description: The largest ratio of initial blank diameter to punch diameter that can be drawn into a sound cup in one step without failure.
tags:
- deep drawing
- formability
- drawing ratio
- anisotropy
- lubrication
- hydroforming
aliases:
- limit draw ratio
- limit drawing ratio
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0381
  resource: /references/R0381.md
  title: An Analysis of Wrinkling in the Swift Cup Test
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0421
  resource: /references/R0421.md
  title: 'Sheet metal forming of magnesium wrought alloys: formability and process technology'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0468
  resource: /references/R0468.md
  title: Environmentally benign tribo-systems for metal forming
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
- id: R0564
  resource: /references/R0564.md
  title: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limiting drawing ratio (LDR) is the largest ratio of initial blank diameter to punch diameter (equivalently blank radius to punch radius) that can be drawn into a cup in one operation without the cup wall failing [^R0456][^R0151][^R0381]. It is the key formability measure in deep drawing tests and is used to compare tooling and lubrication conditions [^R0565][^R0468]. Simple frictionless theory predicts about e, but practical values are usually about 2.0 to 2.2 [^R0412][^R0565].

# Key facts

### Theoretical and practical values
- Simple frictionless Tresca analysis gives LDR = e (about 2.72), which overestimates the practical value [^R0565][^R0564][^R0412].
- The theoretical extreme with frictionless, non-hardening material is exp(1) = 2.72; practical values of about 2 are obtained using exp(0.6 to 0.7) [^R0412].
- Practical LDR is usually in the range 2.0 to 2.2 [^R0565][^R0564][^R0412].
- Some sheet metals lie between 2.0 and 2.5 [^R0381].
- Conventional deep drawing gives a maximum LDR of about 2.2, producing a cup height about equal to punch diameter [^R0456][^R0455].

### Factors that raise the LDR
- Normal anisotropy R (or r) greater than 1 strengthens the cup wall and raises the LDR [^R0412][^R0565][^R0381]. For cold-rolled steel with r between 1 and 2, the LDR changes from about 2.3 to 2.6 [^R0456][^R0455].
- A larger bend ratio (die corner radius) raises the LDR [^R0565][^R0412].
- Lower friction coefficient, i.e. better lubrication, improves the LDR [^R0412][^R0565].
- Changing the failure mode with expanding punch segments or hydrostatic external pressure raises the LDR for steel from about 2.3 to 3.1 [^R0456][^R0455].
- For 70/30 brass with high strain-hardening exponent n and low r, the experimental LDR rose from 2.19 to 3.45 with the modified process [^R0456][^R0455].
- Hydro-mechanical deep drawing with fluid pressure reaches LDR of 2.7 and above, with less thinning than conventional drawing [^R0456][^R0455].
- Sheet hydroforming increases the limit drawing ratio [^R0488].
- Hydroforming can reach about 2.5 and in specific circumstances over 3, while it is generally limited to about 2 to 3 [^R0499].
- Reverse redrawing under hydraulic counter pressure produced cups with drawing ratios of 3.3 and 4.6 in soft aluminum [^R0488].

### Factors that reduce the LDR
- Higher blank-holder force reduces the LDR [^R0565].
- Greater strain hardening reduces the LDR [^R0565].
- A small bend ratio rho/t increases thickness reduction and lowers die wall load-carrying capacity, reducing the LDR [^R0412][^R0565].
- The LDR is set by the load-carrying capacity of the cup wall and the flange [^R0572].

### Magnesium sheet
- At room temperature (about 5 C in the tests) AZ31B could be drawn at a ratio of 1.45, while AZ61B and M1 fractured early [^R0421].
- AZ31B reached a maximum limit drawing ratio of 2.52 at 200 C, while AZ61B and M1 reached about 2.20 to 2.25 [^R0421].
- LDR above 2.2 was achieved for AZ31B at a punch velocity of about 100 mm/s [^R0421].
- LDR of magnesium decreases considerably as punch velocity increases, because higher velocities require higher stresses and give lower maximum strain [^R0421].
- Lowering the punch temperature below the die and blank-holder temperature can significantly increase the LDR of magnesium sheet [^R0421].

### Blank size effects
- Too large a blank produces a force that prevents draw-in and causes punch piercing; too small a blank fails to reach the correct draw depth [^R0499].
- If the blank is much larger than the LDR, the flange unloads while the punch head continues stretching, complicating analysis [^R0456].
- Failure in the cup usually occurs in material over the punch head profile radius [^R0456].
- Too low liquid pressure in hydroforming causes wrinkles and too high pressure causes fracture [^R0488].

### Example
- For a 50 mm punch with LDR of 2, the initial blank diameter should be about 100 mm [^R0412].

# Equations
- $\text{LDR} = D/d$, where $D$ is the largest initial blank diameter drawable without failure and $d$ is the punch diameter [^R0151][^R0456].
- $\text{LDR} = b/a = R_0/r_i = \exp(\eta)$, where $b$ or $R_0$ is the blank radius, $a$ or $r_i$ is the punch (cup) radius, and $\eta$ is a reduced factor; $\eta = 1$ gives $e \approx 2.72$ [^R0381][^R0412].
- $\eta = \ln(R_0/r_i) + \frac{\mu B}{\pi R_0 t_0 Y}\exp\left(\frac{\mu\pi}{2}\right)$, the condition for maximum sheet size with Tresca yield, where $\mu$ is the friction coefficient, $B$ the blank-holder force, $t_0$ the initial thickness and $Y$ the yield stress [^R0412].
- $\text{LDR} = r_0/r_i = e \approx 2.72$, the simple-theory value, where $r_0$ is blank radius, $r_i$ punch radius and $e$ the base of natural logarithms [^R0564][^R0565].

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [hydromechanical deep drawing](/tooling_equipment/hydromechanical-deep-drawing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [swift cup test](/testing_characterisation/swift-cup-test.md)
- [cup wall stress](/formability_failure/cup-wall-stress.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 9
[^R0381]: An Analysis of Wrinkling in the Swift Cup Test (1980), p. 1, 7
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 228, 229, 235, 236, 237
[^R0421]: Sheet metal forming of magnesium wrought alloys: formability and process technology (2001), p. 2, 3, 4
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 22, 64, 68
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 22, 64, 68, 356, 401
[^R0468]: Environmentally benign tribo-systems for metal forming (2010), p. 13, 15
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 1, 3, 4, 5
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 16, 17
[^R0564]: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2, 6
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4
