---
type: Model
title: overstress model
description: A viscoplastic constitutive model in which the effective flow stress exceeds the static hardening stress by a non-negative overstress term depending on strain rate.
tags:
- viscoplasticity
- overstress model
- constitutive model
- strain rate sensitivity
- sheet forming
- flow stress
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The overstress model is a viscoplastic constitutive model in which the effective stress exceeds the static hardening (rate-independent) flow stress by an overstress term that depends on effective strain and effective strain rate [^R0455][^R0456]. It is used to describe rate sensitivity in sheet forming simulation [^R0455]. When the overstress term is zero, the inviscid theory is recovered [^R0456].

# Key facts

### Formulation
- The effective stress equals the static hardening stress K(epsilon) plus a non-negative function g of effective strain and strain rate; the inviscid theory is recovered when g is zero [^R0456].
- With an additive rate term, stress-strain curves at different strain rates lie higher than but parallel to the static curve [^R0455].
- The static yield function K(epsilon) is found from a uniaxial relaxation test in which the stress relaxes to a steady value as strain rate goes to zero [^R0455].

### Fitted parameters and application
- For AK steel, static hardening was fitted as K = 482.7 MPa times (epsilon + 0.007707) to the power 0.22, and the overstress function was fitted with a reference strain rate of 0.000137/s [^R0456].
- The logarithmic overstress model was used to examine the influence of punch velocity on strain distribution, and the authors report that strain distributions depend weakly on punch velocity [^R0455][^R0456].

### Numerical implementation
- The viscoplastic constitutive relation is inverted to give stress rates from strain rates, and the plastic strain rate is solved from an implicit relation between effective stress and strain rate [^R0455].

### Limitations
- The procedure described in the source works only for positive strain-rate sensitivity; negative strain-rate sensitivity, found in many automotive aluminum alloys, was not handled [^R0456].

# Equations
- Overstress form with additive rate term: $\bar{\sigma} = K(\bar{\varepsilon}) + \eta(\dot{\bar{\varepsilon}}/\dot{\gamma})$ [^R0455], where $\bar{\sigma}$ is effective stress, $K$ is the static hardening stress, $\eta$ is a rate-dependent overstress function, $\dot{\bar{\varepsilon}}$ is effective strain rate, and $\dot{\gamma}$ is a reference strain rate.
- Overstress postulate: $\bar{\sigma} = K(\bar{\epsilon}) + g(\bar{\epsilon}, \dot{\bar{\epsilon}})$ [^R0456], where $g$ is the rate-dependent overstress function.
- Multiplicative overstress form, in which work hardening increases with strain rate: $\bar{\sigma} = K(\bar{\epsilon})\left[1 + \phi(\dot{\bar{\epsilon}}/\gamma)\right]$ [^R0456], where $K$ is the static flow stress, $\phi$ is a material function, and $\gamma$ is a reference strain rate.

# Practical guidance
- The procedure in the source applies only to positive strain-rate sensitivity; it should not be relied on for materials with negative strain-rate sensitivity such as many automotive aluminum alloys [^R0456].

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [elastic-viscoplastic analysis](/process_design_simulation/elastic-viscoplastic-analysis.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [strain-rate effects](/rate_temperature/strain-rate-effects.md)
- [elastic-viscoplastic finite element method](/process_design_simulation/elastic-viscoplastic-finite-element-method.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 373, 393, 395, 400
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 372, 373, 374, 398, 400
