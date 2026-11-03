---
type: Model
title: Hill zero extension model
description: Hill's zero extension model predicts localized necking along the zero extension direction and is used to model the left branch of the forming limit diagram.
tags:
- hill model
- zero extension
- necking
- fld left branch
- forming limit
- lankford coefficient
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
Hill's zero extension model assumes that a localized neck forms along the zero extension direction, where thinning and hardening effects balance. It is used to predict the left branch of the forming limit diagram (FLD). The model is physically valid only for negative loading ratio alpha.[^R0320]

# Key facts
- Hill's model assumes a local neck forms along the zero extension direction, where thinning and hardening effects balance.[^R0320]
- The model is physically valid only for negative loading ratio alpha, so it applies only to the left branch of the FLD.[^R0320]
- Hill's left-branch theory for the strain-based FLD is independent of the Lankford coefficient R and the yield surface order p.[^R0320]
- For an isotropic sheet, uniaxial loading gives localized necking at a major strain of about 2 times the characteristic strain.[^R0320]
- In general, the major strain at localized necking is (1+R) times the characteristic strain.[^R0320]
- In a standard tensile test, the uniform elongation (true strain) can be approximated as equal to the hardening exponent n.[^R0320]

# Equations
- $\varepsilon_{major}=(1+R)\,\varepsilon_p$ at $\alpha=-\frac{R}{1+R}$, giving the major strain at localized necking on the left branch. Here $\varepsilon_{major}$ is the major strain, $\varepsilon_p$ is the characteristic elongation term that replaces n, $R$ is the Lankford coefficient, and $\alpha$ is the loading ratio.[^R0320]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)

[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 3, 4
