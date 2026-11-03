---
type: Model
title: stress based forming limit diagram
description: A forming limit diagram expressed in stress space, proposed as a universal, less path-sensitive failure criterion for sheet metal forming simulation.
tags:
- forming limit
- stress based fld
- failure criterion
- hardening law
- sheet metal
- path dependence
sources:
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A stress based forming limit diagram (FLD) represents the minor and major true stress at failure in principal stress space, as an alternative to the conventional strain based forming limit curve. It is proposed as a universal failure criterion for sheet metal forming simulations, and it is considered less sensitive to strain path. Its use depends on a hardening law to convert limit strains into limit stresses.

# Key facts

### Origin and purpose
- Stress based diagrams were introduced by Embury's group and developed by Arrieux and Stoughton [^R0298]
- It is proposed as a universal failure criterion for numerical simulation of forming processes at the design stage, which can lead to more robust processes and faster time to market [^R0296]
- Prior to this research no analytical models existed for direct prediction of a general stress based FLD [^R0296]
- A closed form analytical solution that predicts both stress based and strain based FLDs and reasonably matches experimental data in both stress and strain space is presented [^R0296]

### Path sensitivity
- Converting Graf and Hosford strain based FLCs for eleven prestrain cases to stress space with Barlat's 1989 yield criterion collapses them to a single curve, showing the stress based FLD is less path sensitive [^R0296]
- Stress based diagrams are nearly path independent mainly because the hardening curve flattens: large increases in equivalent strain give only small increases in equivalent stress [^R0298]
- Stress based diagrams are not simple bijections of strain based ones when kinematic or distortional hardening is used, so they can then contain different information [^R0298][^R0296]

### Limitations and open issues
- The stress based FLD only predicts tearing; buckling or wrinkling require a separate failure criterion [^R0296]
- The stress based FLD is not a substitute for the strain based FLD for judging formability, since the stress and strain curves relate differently depending on material properties [^R0296]
- The stress based FLD has not been experimentally validated as of this thesis, a main criticism of the approach [^R0296]
- Experimental confirmation requires a biaxial test device, and further device refinements were needed before biaxial experiments could start [^R0296]
- Obtaining experimental data in stress space is more difficult than in strain space [^R0298]

# Equations
- Combined Swift-Voce hardening law used to convert strains to stresses: $\sigma_{eq} = K(1-\alpha)(\varepsilon_0+\varepsilon_{eq})^n + \alpha[\sigma_0 + R_{sat}(1-e^{-C_r \varepsilon_{eq}})]$ [^R0298]
- Symbols: $\sigma_{eq}$ equivalent stress; $K$, $\varepsilon_0$, $n$ Swift coefficients; $\sigma_0$, $R_{sat}$, $C_r$ Voce coefficients; $\alpha$ mixing weight; $\varepsilon_{eq}$ equivalent plastic strain [^R0298]

# Practical guidance
- Use the stress based FLD as a failure criterion for tearing in simulations, and pair it with a separate criterion for buckling or wrinkling [^R0296]
- Do not use the stress based FLD as a direct replacement for the strain based FLD when judging formability [^R0296]

# Related concepts

- [hardening law](/hardening_microstructure/hardening-law.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [biaxial testing device](/testing_characterisation/biaxial-testing-device.md)
- [strain based forming limit curve](/formability_failure/strain-based-forming-limit-curve.md)
- [stress concentration factor](/formability_failure/stress-concentration-factor.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [power hardening law](/hardening_microstructure/power-hardening-law.md)
- [equivalent strain based forming limit diagram](/formability_failure/equivalent-strain-based-forming-limit-diagram.md)
- [equivalent strain](/plasticity/equivalent-strain.md)

[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 2, 3, 16, 17, 27, 65
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 2, 4, 5
