---
type: Property
title: forming tension in sheet
description: Force per unit width carried by the sheet in the major and minor directions during stamping, which governs the strain distribution and failure.
tags: []
sources:
- id: R0561
  resource: /references/R0561.md
  title: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force per unit width carried by the sheet in the major and minor directions during stamping, which governs the strain distribution and failure.

# Key facts

- Major principal tension in plane strain equals sheet stress times thickness and reaches a maximum at a limit strain; beyond this the local tension falls and the sheet fails at that point while other regions unload elastically.[^R0561]
- In plane strain the minor tension is half the major tension (T2 = T1/2).[^R0561]
- The side-wall tension is constant between the punch corner and die corner, and the side wall will split once its maximum tension is reached.[^R0561]

# Equations

- $T_1 = 2K t_0 \sqrt{3}\left(\varepsilon_0+\frac{2}{\sqrt{3}}\varepsilon_1\right)^n \exp(-\varepsilon_1)$ — Plane strain major tension per unit width; K strength coefficient, n hardening exponent, epsilon_0 initial strain offset, epsilon_1 major strain, t_0 initial thickness.[^R0561]
- $\varepsilon_1^* = n - \frac{\sqrt{3}}{2}\varepsilon_0$ — Major strain at which tension is maximum (limit strain for the process), with n the hardening exponent and epsilon_0 the initial strain offset.[^R0561]

# Related concepts

- [limit strain](/formability_failure/limit-strain.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5, 9
