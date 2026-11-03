---
type: Model
title: linear stability analysis
description: Perturbation method that predicts growth of small disturbances about a homogeneous stretching solution, used to estimate neck wavelength and necking onset in sheet and bar.
tags:
- linear stability
- necking
- perturbation
- growth rate
- cumulative instability index
- dynamic necking
sources:
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Linear stability analysis is a perturbation method that determines the growth rate of small disturbances superposed on a homogeneous stretching solution. The growth rate is obtained from a characteristic cubic equation, and a cumulative instability index summed over loading time is used to predict neck wavelength and necking onset. The method is analytical and must be calibrated against a finite element run. [^R0338][^R0341]

# Key facts

### Method and formulation
- The growth rate of perturbations is found as the positive real root of a cubic equation for a given loading time. [^R0341]
- A cumulative instability index is summed over loading time to find the critical wavenumber. [^R0341]
- The perturbation is assumed to represent the onset of diffuse necking; instability occurs when the real part of the growth rate is positive. [^R0338]
- A neck is assumed to form when the cumulative instability index reaches a critical value Ic. [^R0341]

### Calibration
- The method is calibrated using one finite element calculation with a von Mises material to find the critical cumulative index Ic that turns a perturbation mode into a neck. [^R0341]
- Ic = 3.75 was calibrated from finite element results for a von Mises material at strain rate 40000 per second. [^R0341]
- The calibrated Ic value depends on strain rate and imperfection amplitude: Ic = 3.75 at 4000 to 40000 1/s with 0.2 percent imperfection, Ic = 2 at 8000 1/s, and Ic = 4.2 at 60000 1/s. [^R0341]
- Predictions degrade as the strain rate moves away from the calibration value. [^R0341]

### Relation to necking and simulation
- The stability analysis does not compute the necking strain directly, but the critical perturbation growth correlates with it; the necking strain is found from finite element simulation. [^R0338]
- The critical perturbation wavelength from linear stability analysis (about 2.1 times thickness) closely matches the finite element critical cell size (about 2.2 times thickness). [^R0341]

# Equations
- $B_3\bar\eta^3 + B_2\bar\eta^2 + B_1\bar\eta + B_0 = 0$, where $\bar\eta$ is the dimensionless growth rate of a perturbation with dimensionless wavenumber $\bar\xi$ and $B_0$ to $B_3$ are coefficients of the characteristic cubic. [^R0338]
- $\hat{\eta}^3 B_3+\hat{\eta}^2 B_2+\hat{\eta}B_1+B_0=0$, a cubic whose positive real root gives the dimensionless growth rate of the perturbation. [^R0341]
- $I=\int_0^t \hat{\eta}^+ \dot{\bar\varepsilon}_1\,dt$, the cumulative instability index, where $\hat{\eta}^+$ is the positive growth rate, $\dot{\bar\varepsilon}_1$ is the strain rate and $t$ is loading time; a neck forms when $I$ reaches $I_c$. [^R0341]

# Practical guidance
- Calibrate Ic with a single finite element run for the material and loading condition of interest, since Ic varies with strain rate and imperfection amplitude. [^R0341]
- Expect reduced accuracy when the strain rate differs substantially from the calibration strain rate. [^R0341]

# Related concepts

- [dynamic necking](/formability_failure/dynamic-necking.md)
- [necking strain](/formability_failure/necking-strain.md)
- [inertia](/rate_temperature/inertia.md)
- [effective instability](/process_design_simulation/effective-instability.md)
- [dynamic necking instability](/formability_failure/dynamic-necking-instability.md)
- [critical instability index](/process_design_simulation/critical-instability-index.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [critical cell size](/formability_failure/critical-cell-size.md)

[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 12, 14, 15, 16
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 21, 26, 27, 31, 36, 39, 40
