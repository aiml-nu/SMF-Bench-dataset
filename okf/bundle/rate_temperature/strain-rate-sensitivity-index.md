---
type: Property
title: strain rate sensitivity index
description: The strain rate sensitivity index m is the exponent describing how flow stress rises with strain rate, controlling neck growth and post-necking ductility.
tags:
- strain rate sensitivity
- flow stress
- necking
- formability
- superplasticity
- m-value
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain rate sensitivity index m is the exponent in the flow stress law sigma = B*epsilon_dot^m that describes how strongly flow stress increases with strain rate. At room temperature most metals have a small m, which makes necks localise quickly. A larger m delays neck growth and improves formability [^R0412].

# Key facts

### Definition and measurement
- At room temperature metal properties are generally insensitive to strain rate, but the effect becomes relevant when cross-head speed is changed during a test [^R0412].
- The flow stress model is extended to sigma = K epsilon^n epsilon_dot^m, and m is computed from the stress ratio and strain rate ratio between two test rates [^R0412].
- m is measured from flow stress at two strain rates in duplicate tests, or by a change-of-rate test within one specimen where the stress rise after a rate jump gives m [^R0412].

### Effect on necking and ductility
- For most metals at room temperature m is small, so the strain rate difference between the neck and the uniform region grows quickly and the neck localises rapidly, leading to early fracture [^R0412].
- Positive strain rate sensitivity enhances forming, mainly by increasing the difference between total elongation and uniform elongation (post-necking ductility) [^R0412].
- Materials with higher m show higher post-uniform elongation (epsilon_t minus epsilon_u), while the maximum uniform elongation is little affected [^R0412].
- Higher m delays neck growth after instability and generally improves the forming limit [^R0412].
- Increasing strain rate lowers the forming limit when m is positive, and the effect depends on the material m value [^R0412].

### Typical values
- Superplastic materials have m around 0.3 or higher, giving very gradual neck growth and elongations of several hundred percent, typically around 100 to 300 percent [^R0412].
- Molten glass with m close to 1 can deform almost indefinitely [^R0412].

# Equations
- $m = \frac{\log(\sigma_2/\sigma_1)}{\log(\dot\varepsilon_2/\dot\varepsilon_1)}$, where $m$ is the strain rate sensitivity index, $\sigma_1$ and $\sigma_2$ are flow stresses at strain rates $\dot\varepsilon_1$ and $\dot\varepsilon_2$ [^R0412].
- $m = \frac{\ln(\sigma_1/\sigma_2)}{\ln(\dot\varepsilon_1/\dot\varepsilon_2)}$, the same ratio of log stress change to log strain rate change between rates 1 and 2 [^R0412].
- $\sigma_1 = B\,\dot{\varepsilon}_1^{\,m}$, where $\sigma_1$ is flow stress, $B$ is a fit constant (analogous to K in the Hollomon law), $\dot{\varepsilon}_1$ is the true major strain rate, and $m$ is the strain rate sensitivity index [^R0412].
- $\sigma = C\dot{\varepsilon}^{m}$, where $\sigma$ is flow stress, $C$ is a strength constant, $\dot{\varepsilon}$ is strain rate and $m$ is the rate sensitivity [^R0412].
- $\dot{\varepsilon} = v/L$, where $\dot{\varepsilon}$ is the true strain rate, $v$ is cross-head speed and $L$ is the instantaneous gauge length [^R0412].

# Practical guidance
- Measure m either from two duplicate tests at different rates or from a change-of-rate test on one specimen [^R0412].

# Related concepts

- [necking](/formability_failure/necking.md)
- [superplasticity](/rate_temperature/superplasticity.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [total elongation](/formability_failure/total-elongation.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [neck growth](/rate_temperature/neck-growth.md)
- [post-uniform elongation](/formability_failure/post-uniform-elongation.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 25, 26, 29, 30, 128, 129, 130, 154, 155, 166, 170
