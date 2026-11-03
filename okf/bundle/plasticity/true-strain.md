---
type: Property
title: true strain
description: True (logarithmic) strain is the natural logarithm of the ratio of current to original dimension, the standard strain measure for large plastic deformation in sheet metal forming.
tags:
- true strain
- logarithmic strain
- large deformation
- plasticity
- necking
- sheet metal
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0367
  resource: /references/R0367.md
  title: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
True strain is the natural logarithm of the ratio of instantaneous (current) length to original length, obtained by integrating incremental length change over the current length [^R0124][^R0128]. It is the fundamental strain measure for forming and is more accurate than engineering strain at large deformation [^R0124]. For small strains it is almost identical to engineering strain [^R0128].

# Key facts

### Additivity and sign
- True strains are additive over successive forming stages, so total strain is the sum of stage strains; nominal strains are not additive [^R0317][^R0317].
- Corresponding tensile and compressive deformations have the same true strain magnitude with opposite sign [^R0317].
- For metals with constant volume the sum of the three true normal strains equals zero [^R0317].

### Relation to engineering strain
- True strain is nearly equal to engineering strain at small strains but differs significantly at large strains [^R0556].
- True strain equals ln(1 + engineering strain) [^R0128][^R0317].
- A true strain of 1.0 corresponds to about 271.8 percent elongation or 63.2 percent reduction in area, so it is not 100 percent elongation [^R0367].
- Neglecting the distinction between true and engineering strain introduces about 3.8% error in moment at R/t=1 and less than 0.64% for R/t above 5 [^R0068].
- Differences from engineering strain are small for R/t above 5 and a few percent at R/t of 2 [^R0068].

### Necking and area-based form
- After necking begins, true strain is expressed in terms of area in the necked region, assuming constant volume, since the instantaneous length is indeterminate [^R0367].
- The maximum uniform strain is the true strain at maximum load; the true stress-strain curve cannot be calculated beyond it because necking invalidates the uniform-strain relation [^R0556].
- Because most materials do not reach a true strain of 1.0 before failure, the proportionality constant must be found by extrapolation of the log-log plot [^R0367].

### Sheet and drawing
- Principal true strains are computed as the natural logarithm of final over original dimension; thickness strain is ln(t/t0) [^R0412].
- Worked example: an 8 by 8 mm square becoming 9.4 by 6.5 mm gives epsilon_1 of about 0.161 and epsilon_2 of about -0.208 to -0.21 [^R0412].
- For uniaxial tension of an isotropic material the width and thickness true strains are each minus one half of the axial true strain [^R0559].
- Without friction or redundant work, deformation in drawing is homogeneous and the true strain depends only on the area ratio [^R0403][^R0367].

### Validity
- Integrated logarithmic strains may be used safely only if the process is monotonic, proportional (constant strain ratio), and the principal directions are fixed in the material [^R0559].

# Equations
- $\varepsilon_T = \ln(L_f / L_o) = \ln(\varepsilon_E + 1)$, where $L_f$ is final length, $L_o$ original length, $\varepsilon_E$ engineering strain [^R0128][^R0128][^R0128]
- $\varepsilon=\ln\frac{l}{l_0}$, where $l$ is current length and $l_0$ initial length [^R0317][^R0556][^R0559]
- $\varepsilon=\ln(1+e)$, converting nominal strain $e$ to true strain $\varepsilon$ [^R0317]
- $\varepsilon_t = \ln(L/L_0) = \ln(A_0/A)$, where $L$ and $L_0$ are instantaneous and original lengths and $A$ and $A_0$ the instantaneous and original areas, assuming constant volume [^R0367]
- $\varepsilon = \ln \frac{A_o}{A_f}$, where $A_o$ is original area and $A_f$ final area [^R0403]
- $\varepsilon_i=\ln\frac{l_i}{l_{i,0}}$, true strain along direction $i$, with $l_i$ final and $l_{i,0}$ original length [^R0412]
- $\varepsilon_u=\ln\left(1+\frac{E_u}{100}\right)$, maximum uniform true strain from maximum uniform elongation $E_u$ in percent [^R0556]

# Practical guidance
- Use true strain for large deformations and for stage-wise forming where strains must be summed [^R0124][^R0317].
- Apply integrated logarithmic strains only to monotonic, proportional processes with fixed principal directions [^R0559].

# Related concepts

- [true stress](/plasticity/true-stress.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [effective strain](/plasticity/effective-strain.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [nominal strain](/plasticity/nominal-strain.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [necking](/formability_failure/necking.md)
- [flow stress](/plasticity/flow-stress.md)
- [rod/wire drawing](/tooling_equipment/rod-wire-drawing.md)
- [strain ratio beta](/formability_failure/strain-ratio-beta.md)

[^R0068]: Springback (2006), p. 7
[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 8
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 6, 7, 9
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 70, 71, 72
[^R0367]: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577) (1971), p. 17, 18
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 156
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 78
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6, 7
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3
