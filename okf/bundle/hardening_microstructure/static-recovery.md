---
type: Phenomenon
title: static recovery
description: Thermally activated softening of cold-worked metals by dislocation rearrangement and annihilation before recrystallization.
tags:
- static recovery
- annealing
- dislocations
- stored energy
- recrystallization
- aluminium alloys
sources:
- id: R0109
  resource: /references/R0109.md
  title: Strengthening nanostructured metals through dynamic recovery
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Static recovery is the thermally activated restoration of a cold-worked metal's microstructure and properties during post-deformation annealing, before recrystallization. It proceeds by rearrangement and annihilation of dislocations, lowering stored energy and partially restoring pre-deformation properties [^R0110]. It occurs during unloaded annealing or holding, and can soften coarse-grained materials while strengthening nanostructured ones [^R0109].

# Key facts

### Onset and temperature dependence
- Static recovery of dislocations becomes significant above about 0.3 Tm; below that, stored deformation energy is retained because atomic mobility is insufficient [^R0110].
- Lower annealing temperature usually favors recovery because many recovery mechanisms have lower activation energy than recrystallization [^R0111].
- Static recovery may be enhanced by high stacking fault energy, high stored energy, low solute and particle concentration, and high annealing temperature [^R0111].
- Solutes retard dynamic recovery and stabilize the deformed microstructure, so more significant static recovery is usually observed in solid solutions than in high purity metals [^R0111].

### Mechanisms and substructure
- During recovery dislocations rearrange into lower-energy configurations or annihilate, forming sub-grains; in Mg-containing Al alloys the substructure is more sheets of dislocations than closed cells [^R0110].
- In Al-Mg alloys recovery proceeds in steps: dislocations first clear from sub-grain interiors, then sub-grain walls thin, and finally sub-grains grow, which can lead to recrystallization [^R0110].
- Recovery is controlled by dislocation climb, glide, cross slip, or diffusion of self atoms or solute, and reduces dislocation line length mainly by annihilation of opposite-sign dislocations [^R0110].
- Recovery is driven by stored deformation energy; the region with the highest stored energy and lowest activation energy recovers first [^R0110].
- During static recovery dislocations migrate, annihilate and form more stable configurations, and dislocation-solute interactions relax, causing a decrease in yield stress [^R0279].

### Property changes
- Holding pre-strained AA5754 at room temperature in air lets static recovery regain strain hardening and ductility and further reduces the yield strength [^R0279].
- Recovered samples show increased hardening rate on reloading because the stable dislocation configurations restrict dislocation movement [^R0279].
- In core AA6XXX, hardness and X-ray line broadening begin recovering well before recrystallization; hardness changes little up to about 80°C, then drops gradually until about 294°C [^R0110].
- Recovery of core AA6XXX is distinct and prolonged, lasting until recrystallization starts between 325°C and 341°C during 2-minute isochronal anneals [^R0110].
- Recovery is usually measured by bulk techniques such as changes in physical or mechanical properties because microstructural changes are too subtle for optical microscopy [^R0110].
- Nanostructured metals: low-temperature annealing can strengthen rather than soften. Proposed explanations include reduced internal stresses, changes in grain boundary structure and decreased crystal defect density [^R0109].

# Equations
- Recovery kinetics: $\frac{dP}{dt}=-K_0\exp\left(-\frac{Q_0-\beta P}{RT}\right)$ where $P$ is stored energy (proportional to dislocation density), $t$ annealing time, $T$ annealing temperature, $R$ gas constant, $Q_0$ activation energy at end of recovery, $K_0$ and $\beta$ fitting parameters associated with active recovery mechanisms [^R0111].
- Residual yield strength fraction: $R=\frac{\sigma_{0}^{deformed}(t)-\sigma_{0}^{as\_received}}{\sigma_{0}^{deformed}-\sigma_{0}^{as\_received}}$ where $R$ is the fraction remaining after recovery time $t$, relative to deformed and as-received yield strengths [^R0279].
- Recovery model: $R=1-A\,t^{\,kT/v}$ where $R$ is residual yield strength fraction, $t$ recovery time, $k$ Boltzmann constant, $T$ absolute temperature, $A$ annealing coefficient, and $v$ coefficient for initial dislocation density and solute concentration. This form was reconstructed from garbled text and should be treated with caution [^R0279].

# Practical guidance
- Recovery can be tracked with bulk property measurements such as hardness, yield strength and X-ray line broadening rather than optical microscopy [^R0110][^R0279].

# Related concepts

- [recrystallization](/hardening_microstructure/recrystallization.md)
- [activation energy](/hardening_microstructure/activation-energy.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [stored energy](/hardening_microstructure/stored-energy.md)
- [stored energy of deformation](/hardening_microstructure/stored-energy-of-deformation.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [recovery](/hardening_microstructure/recovery.md)
- [solute drag](/hardening_microstructure/solute-drag.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0109]: Strengthening nanostructured metals through dynamic recovery (2025), p. 2, 3
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 28, 29, 30, 32, 95, 107, 108
[^R0111]: Deformation Microstructure and Recovery (2020), p. 4, 9, 10, 12
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 3, 5
