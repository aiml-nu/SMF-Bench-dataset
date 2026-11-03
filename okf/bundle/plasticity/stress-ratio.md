---
type: Property
title: stress ratio
description: The stress ratio alpha (sigma2/sigma1) is the ratio of minor to major in-plane principal stress in plane-stress sheet forming, linked to the strain ratio beta and governing necking behaviour.
tags:
- stress ratio
- plane stress
- principal stress
- necking
- strain ratio
- forming limit
sources:
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The stress ratio is the ratio of the intermediate (minor) to the largest (major) principal stress in a plane-stress sheet, written alpha = sigma2/sigma1 (also lambda in some notes) [^R0332][^R0403][^R0412][^R0559]. It is related to the strain ratio beta through the Levy-Mises flow rule [^R0412][^R0559]. It sets the stress state in sheet forming and governs the onset and mode of necking [^R0332][^R0576].

# Key facts

### Definition and reference values
- Alpha is defined with sigma1 as the larger principal stress; in uniaxial tension alpha is 0 because sigma2 is zero [^R0412][^R0559][^R0403].
- Alpha equals 1 for equi-biaxial stretching, 0 for uniaxial tension, -1/2 for plane strain, -1 for drawing, and tends to minus infinity for uniaxial compression [^R0412].
- Plane strain corresponds to a stress ratio of 1/2 and biaxial stretching to alpha = 1 [^R0576].
- Some notes give plane strain at alpha = 1/2 and drawing at alpha = -1/2 with beta = -1 [^R0412][^R0412]; the -1/2 plane-strain value in the list above is stated for alpha in a different sign convention, so the two sets of values should be checked against the source before use [^R0412][^R0576].

### Relation to strain ratio and proportional processes
- Alpha is related to beta through the Levy-Mises flow rule, giving alpha = (2beta+1)/(2+beta) for plane stress [^R0412][^R0559].
- In uniaxial tension the strain ratio beta is -1/2; for a general plane-stress process beta is the ratio of the second to first strain increments [^R0559].
- Under plane stress with sigma3 = 0, alpha fixes beta for a proportional process, and both define a point on the forming limit curve [^R0412].
- Alpha and beta are both constant in proportional processes [^R0412].

### Necking and stability
- The stress ratio lambda controls whether unstable flow occurs by diffuse or localized necking [^R0332].
- In punch stretching of clamped sheet lambda exceeds 1/2 and localized necking is precluded [^R0332].
- A stress ratio near 1/2 gives equal strain increments in the two in-plane directions for isotropic sheet, and the two necking modes become equivalent [^R0332].
- With balanced biaxial tension outside the neck, strain concentration moves the groove stress state toward plane strain, increasing groove strength under the Huber-Mises criterion but not under the Tresca criterion [^R0456].

### Stress magnitudes
- In plane stress, sigma1 is 1.15 times the effective stress in plane strain (alpha = 1/2), while in uniaxial tension sigma1 equals the effective stress [^R0412].
- In drawing (alpha = -1/2) the major stress is only about 0.58 times the effective stress, so drawing needs much less force than uniaxial tension for the same yielding [^R0412].

# Equations
- $\lambda=\sigma_2/\sigma_1$: stress ratio, intermediate principal stress over largest principal stress (sigma3 = 0 in plane stress) [^R0332].
- $\alpha=\sigma_2/\sigma_1$: stress ratio from in-plane principal stresses in directions 2 and 1 [^R0403][^R0412][^R0412].
- $\sigma_1=\frac{\bar{\sigma}}{\sqrt{1-\alpha+\alpha^2}}$: major principal stress from effective stress $\bar{\sigma}$ and stress ratio $\alpha$ [^R0412][^R0412].
- $\sigma_2=\alpha\sigma_1$: minor principal stress from the stress ratio and major stress [^R0412].
- $\alpha=\frac{2\beta+1}{2+\beta}$: relation of stress ratio $\alpha$ to strain ratio $\beta$ for plane stress [^R0559][^R0412].

# Related concepts

- [strain ratio](/plasticity/strain-ratio.md)
- [yield locus](/plasticity/yield-locus.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [plane stress](/plasticity/plane-stress.md)
- [effective stress](/plasticity/effective-stress.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [localized necking](/formability_failure/localized-necking.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [necking](/formability_failure/necking.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 16, 17, 19
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 179
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 43, 44, 80, 83, 94, 96, 97, 130, 141
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 224
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 11
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8
