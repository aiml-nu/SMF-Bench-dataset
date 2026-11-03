---
type: Property
title: strain rate sensitivity factor
description: Exponent m describing how flow stress increases with strain rate, important for warm and hot forming FLDs.
tags: []
sources:
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Exponent m describing how flow stress increases with strain rate, important for warm and hot forming FLDs.

# Key facts

- At elevated temperatures the strain rate sensitivity m is often assumed constant but is only an approximation and depends on strain and temperature, with K, n and m all temperature dependent.[^R0320]
- The formability of sheet metals generally increases with temperature in warm and hot forming.[^R0320]
- Higher temperature and lower strain rate shift the predicted FLC upward in the modelling results.[^R0320]

# Equations

- $\sigma_{eq}=K\,\varepsilon_{eq}^{\,n}\left(\frac{\dot{\varepsilon}_{eq}}{\dot{\varepsilon}_0}\right)^{m}$ — Flow stress with power-law hardening and strain rate sensitivity; K strength coefficient, n hardening exponent, m strain rate sensitivity factor, epsilon_dot_0 reference strain rate.[^R0320]
- $m=\frac{\ln(\sigma_2/\sigma_1)}{\ln(\dot{\varepsilon}_2/\dot{\varepsilon}_1)}$ — Strain rate sensitivity from two flow stresses sigma1, sigma2 at strain rates epsilon_dot_1, epsilon_dot_2.[^R0320]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)

[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 9, 10
