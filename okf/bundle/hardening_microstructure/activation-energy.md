---
type: Property
title: activation energy
description: Energy barrier for the thermally activated recovery process, obtained from the temperature dependence of recovery time at a constant recovery state.
tags:
- activation energy
- recovery
- diffusion
- aluminium alloys
- arrhenius
- sheet metal
sources:
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The activation energy of recovery is the energy barrier for the thermally activated recovery process. It is deduced from how the time needed to reach a given recovery state (constant broadening or hardness) depends on temperature. The value is apparent and is not necessarily constant over the whole recovery.

# Key facts

### Values and alloy dependence
- Apparent activation energy of recovery in core AA6XXX is 1.7 eV [^R0110]
- Apparent activation energy for recovery was about 1.7 eV in core AA6XXX and about 2.9 eV in the inter-alloy region, so recovery in the inter-alloy region is slower [^R0110]
- Higher activation energy in the inter-alloy region may be due to pinning by nano-scale Al-Mn precipitates [^R0110]
- Higher Mg concentration in Al-Mg alloys lowers recovery activation energy (about 2.7 eV at 1% Mg to 2.3 eV at 5% Mg) [^R0110]

### Link to diffusion
- The 1.7 eV value in AA6XXX is close to the activation energy for Mg diffusion in Al (1.3-1.7 eV, cited as 1.36 to 1.7 eV), suggesting Mg diffusion controls recovery [^R0110]
- Self-diffusion in Al (1.27 eV) is too low to explain the observed value [^R0110]

### Non-constancy
- Activation energy for recovery is not constant during recovery; it increases as recovery proceeds and internal stress falls, so a single mechanism may not govern the whole recovery regime [^R0110]

# Equations
- $\ln t \propto \frac{Q}{kT}$, where $t$ is the time to reach a given recovery level, $Q$ is the activation energy, $k$ is the Boltzmann constant and $T$ is the absolute temperature; the slope of $\ln t$ versus $1/T$ gives $Q$ [^R0110]
- $\dot{\beta} \propto \exp\left(-\frac{Q}{kT}\right)$, an Arrhenius-type rate of change of integral breadth $\beta$ at fixed $\beta$, where $Q$ is the apparent activation energy, $k = 8.617\times10^{-5}$ eV/K and $T$ is in K; at constant $\beta$, $\ln t$ is linear in $1/kT$ with slope $Q$ [^R0110]

# Related concepts

- [static recovery](/hardening_microstructure/static-recovery.md)
- [x-ray peak broadening](/testing_characterisation/x-ray-peak-broadening.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)

[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 2, 3, 94, 100, 104, 105, 108, 112, 117
