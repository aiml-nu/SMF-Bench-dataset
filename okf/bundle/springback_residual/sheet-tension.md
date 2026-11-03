---
type: Property
title: sheet tension
description: Sheet tension is the in-plane tensile force per unit width applied to sheet during bending and forming, which strongly reduces springback as it approaches the yield tension.
tags:
- sheet tension
- springback
- bending
- tension
- stress resultant
- sheet forming
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet tension is superimposed in-plane tensile force during bending and forming, and it is the most critical variable for accurate springback prediction. Increasing it reduces springback and its variability. As a stress resultant, tension is force per unit width, equal to stress times current thickness, and it is the preferred working measure in sheet forming models. [^R0068][^R0560]

# Key facts

### Effect on springback
- Tensile stress has a dominant effect on springback, particularly for values approaching the yield tension, so uncertainty in tension leads to large uncertainty in measured springback. [^R0068]
- Increasing sheet tension near the yield tension drastically reduces springback by reducing the through-thickness stress gradient and hence the bending moment. [^R0068]
- For an elastic, perfectly plastic material, springback disappears as normalized sheet tension approaches unity, i.e. when average tensile stress approaches the yield stress. [^R0068]
- Increasing sheet tension during bending reduces springback and its variability and has been the principal industrial solution to inadequate shape fixability. [^R0068]
- Sheet tension is the most critical aspect for springback accuracy in typical sheet forming with R/t between 5 and 25. [^R0068]

### Sources and trade-offs
- Sheet tension in a forming operation depends on binder force, friction with tooling, and the work required to bend, unbend and draw; draw beads add to it. [^R0068]
- Increasing sheet tension moves a forming operation closer to splitting, so optimized operations must balance splitting against excessive springback. [^R0068]

### Tension as a modelling measure
- Tension includes thinning and directly governs tooling forces, which is why it is preferred over stress for modelling sheet processes. [^R0560]
- In sheet forming one principal tension is almost always positive since sheet cannot be pushed at its edge; a negative tension indicates compression. [^R0560]
- Because thickness diminishes in many processes, tension can reach a maximum even while stress keeps rising, limiting the load the sheet can transmit. [^R0560]

# Equations
- $\frac{z_0}{t}=-\frac{T}{2}$: normalized neutral axis location, where $z_0$ is neutral axis position, $t$ is thickness and $T$ is normalized tension (average tensile stress divided by yield stress). The neutral axis shifts toward the inner surface under tension. [^R0068]
- $\frac{R}{r}=1-\frac{3\sigma_0}{E'}\frac{R}{t}\left(1-\frac{T^2}{4}\right)$: springback ratio for elastic perfectly plastic bending with constant thickness, where $\sigma_0$ is yield stress, $E'$ is effective modulus, $R$ is bend radius, $r$ is the radius after springback, $t$ is thickness and $T$ is normalized tension. [^R0068]
- $T=\sigma t$: tension per unit width, where $\sigma$ is current stress and $t$ is current thickness. [^R0560]

# Practical guidance
- Increasing sheet tension during bending is a principal industrial means to reduce springback and its variability, but it must be balanced against the increased risk of splitting. [^R0068]

# Related concepts

- [springback](/springback_residual/springback.md)
- [splitting](/formability_failure/splitting.md)
- [draw bending](/springback_residual/draw-bending.md)
- [variable blank holder force](/tooling_equipment/variable-blank-holder-force.md)
- [yield stress](/plasticity/yield-stress.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [plane stress](/plasticity/plane-stress.md)
- [necking](/formability_failure/necking.md)
- [effective stress](/plasticity/effective-stress.md)

[^R0068]: Springback (2006), p. 2, 5, 8, 9, 11, 18
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 12
