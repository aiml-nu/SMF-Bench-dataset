---
type: Model
title: swift hardening law
description: The Swift hardening law is a power-law isotropic hardening model giving flow stress as a function of equivalent plastic strain, with strength coefficient, pre-strain offset and hardening exponent.
tags:
- hardening
- swift law
- power law
- flow stress
- isotropic hardening
- sheet metal
aliases:
- Swift hardening law
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Swift hardening law is a power-law isotropic hardening relation that expresses flow stress as a function of equivalent plastic strain, using a strength coefficient, a pre-strain offset and a hardening exponent. It describes hardening without saturation and is widely used for monotonic loading in simple sheet forming. It requires three parameters that can be fitted to a uniaxial tensile test.[^R0302][^R0288][^R0337]

# Key facts

### Formulation and parameters
- The law is sigma_f = C(eps0 + eps_eq)^n, where C is the strength coefficient, eps0 the prestrain, eps_eq the equivalent plastic strain and n the strain hardening exponent.[^R0120]
- Swift's law includes an initial yield stress Y0 = k*eps0^n; Hollomon's law is the special case with zero initial yield stress.[^R0337]
- Some sources write the same form with K, n and epsilon_0, or with B and c for the pre-strain offset.[^R0055][^R0058]

### Fitted parameter values
- DC04 steel (0.85 mm): K about 527 MPa and n about 0.216.[^R0055]
- Aluminium 1050-O (1 mm), rolling direction: flow stress fitted as 128(0.004 + eps)^0.207 MPa.[^R0120]
- DC06 (rolling direction): Swift fit gives C_R of 551 MPa, epsilon_0 of 0.00076 and n of 0.251.[^R0324]
- Titanium alloy: B = 1880, c = 0.1915 and n = 0.3729.[^R0058]
- Welded tube base metal (bulge test fit): K about 742.5 MPa, n about 0.236 and eps0 about 0.080.[^R0406]
- DSS sheet: K about 1135 MPa, n = 0.122 and epsilon0 = 0.0001.[^R0404]

### Limitations and sensitivity
- The ordinary Swift law cannot accurately model the nonlinearity of DC06 before about 0.1 true plastic strain.[^R0324]
- The forming limit diagram is strongly sensitive to the hardening coefficient in the Hill-Swift analysis.[^R0337]

### Parameter identification
- Parameters are identified numerically by minimising the difference between simulated and measured force or pressure-displacement responses, using the Nelder-Mead simplex method coupled with finite element simulation.[^R0406]
- For a stainless steel tensile specimen, the optimised parameters gave a maximum stress of about 279 MPa with fracture at about 22% plastic strain in the reported fit.[^R0406]

# Equations
- $\sigma_f = C(\varepsilon_0 + \bar{\varepsilon}_{eq})^{n}$, flow stress, where $C$ is the strength coefficient, $\varepsilon_0$ the pre-strain offset, $\bar{\varepsilon}_{eq}$ the equivalent plastic strain and $n$ the hardening exponent.[^R0120][^R0302]
- $\sigma = K(\varepsilon_0 + \bar{\varepsilon})^{n}$, flow stress, with $K$ the strength coefficient, $\varepsilon_0$ the initial prestrain, $\bar{\varepsilon}$ the effective plastic strain and $n$ the hardening exponent.[^R0055][^R0406][^R0087]
- $\sigma_Y = B(\varepsilon_0 + \bar{\varepsilon}^p)^{n}$, with $B$ the strength coefficient and $\bar{\varepsilon}^p$ the equivalent plastic strain.[^R0058]
- $Y_H = k\varepsilon^{n}$, the Hollomon law as the zero-yield-stress special case of $Y_S = k(\varepsilon_0 + \varepsilon)^{n}$, where $k$ is the strength coefficient.[^R0337]

# Practical guidance
- Fit the three parameters to a uniaxial tensile test or, where needed, identify them inversely by matching simulated and measured force or pressure-displacement responses.[^R0302][^R0406]
- Because forming limit predictions are strongly sensitive to the hardening coefficient, the fitted values should be checked carefully.[^R0337]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [forming limit band](/formability_failure/forming-limit-band.md)
- [modified maximum force criterion](/formability_failure/modified-maximum-force-criterion.md)
- [gurson model](/formability_failure/gurson-model.md)
- [analytical springback model](/springback_residual/analytical-springback-model.md)
- [combined isotropic-kinematic hardening](/hardening_microstructure/combined-isotropic-kinematic-hardening.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [hill48 yield criterion](/plasticity/hill48-yield-criterion.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 136, 142
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 10
[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 2, 3
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 6, 8
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 3
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 86
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 1, 2
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 5, 9
[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 4, 5
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 18, 19, 20, 21, 38
