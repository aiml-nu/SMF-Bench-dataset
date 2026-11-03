---
type: Model
title: coulomb friction
description: 'Coulomb friction law: the interfacial friction (shear) stress is limited to a friction coefficient times the local normal contact pressure, with sticking below the limit and slip at it.'
tags:
- friction
- coulomb
- contact
- metal forming
- simulation
- friction coefficient
sources:
- id: R0021
  resource: /references/R0021.md
  title: Slip and wear at a corner with Coulomb friction and an interfacial strength
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0380
  resource: /references/R0380.md
  title: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Coulomb friction is a friction law in which the tangential (shear) traction at an interface is limited to the product of a friction coefficient and the local normal pressure. Below this limit the contact sticks; when the limit is reached, slip occurs. It is the simplest and most widely used friction model in metal forming simulation.[^R0021][^R0321][^R0353]

# Key facts

### Stick and slip
- Slip occurs if the interfacial shear stress cannot be kept within the Coulomb limit without relative shear displacement.[^R0021]
- A stick condition occurs when the frictional traction is less than the friction coefficient times the normal force; otherwise the contact slips.[^R0153]
- Points where the internal force is below the friction force stick and do not move relative to the tool.[^R0555]
- Under pure Coulomb friction the stick-slip boundary at a contact does not move as wear progresses, so a wear scar cannot extend beyond the initial partial-slip boundary.[^R0021]
- Static friction coefficient governs stick-to-slip switching, while a dynamic coefficient replaces it during slip in the model.[^R0025]

### Friction coefficient
- The friction coefficient depends on surface pressure, sliding velocity, temperature, hydrodynamic lubrication and surface interaction; static and dynamic values can differ.[^R0321]
- Assuming a constant friction coefficient is an imprecise approximation in metal forming, so simulation accuracy with it is low.[^R0353]
- A constant Coulomb coefficient with no rate effects is the most popular model in simulation codes but does not match reality in hydroforming according to ongoing research.[^R0486]
- Coefficient values reported in the notes: 0.4 (with normal penalty parameter 10^5) [^R0153]; 0.2 in flat indenter simulations [^R0024]; 0.15 for unlubricated hole expansion, assumed distributed as N(0.15, 0.0167) [^R0509]; 0.05 in a deep drawing validation study [^R0397]; 0.04 for copper in punch stretching [^R0455].
- The friction coefficient strongly affects forming, but had a near-zero effect on hole expansion ratio in one study because the drawbead prevents blank draw-in.[^R0509]

### Numerical behaviour
- Coulomb friction permits arbitrarily high shear stress when pressure is high, so Coulomb slip at a corner gives singular shear stresses.[^R0021]
- For slip contact the contact bilinear form is non-symmetric, so the system is no longer energy conservative.[^R0153]
- The law is often regularised with a hyperbolic tangent of the tangential gap rate over a small regularisation parameter for numerical stability.[^R0024]
- Used with a penalty method in die contact.[^R0153]
- In the punch stretching model, Coulomb friction is imposed by prescribing a tangential force, computing the resulting normal force, and iterating until the friction coefficient equals the target value.[^R0455]

### Use in simulation
- Coulomb friction was used in FE models of deep drawing between blank and tools [^R0380][^R0397], and between blank holder, sheet, die and punch in bending simulations.[^R0317]
- With Coulomb friction the shear friction stress depends on contact pressure, giving more complex slab equations than Tresca friction.[^R0317]

# Equations
- Coulomb slip criterion: $|q| \le \mu p$, where $q$ is interfacial shear stress, $p$ is normal pressure and $\mu$ is the coefficient of friction.[^R0021]
- Regularised tangential traction: $P_t = \mu |P_n| \tanh\left(\frac{\dot{g}_t}{\epsilon_t}\right)$, where $\mu$ is the friction coefficient, $P_n$ the normal traction, $\dot{g}_t$ the tangential gap rate and $\epsilon_t$ a regularisation parameter.[^R0024]
- Slip shear stress: $\tau_I(0,t)=-\mathrm{sgn}(\partial u_I/\partial t)\,\mu\sigma$, where $\sigma$ is normal contact pressure and $\mathrm{sgn}$ gives the sign of interface velocity.[^R0025]
- Stick condition: $|\alpha_t g_t| \le |\alpha_n g_n|$, where $\alpha_t$ and $\alpha_n$ are tangential and normal penalty parameters and $g_t$, $g_n$ are tangential and normal gaps; otherwise slip occurs.[^R0153]
- Friction force: $\tau = \mu N$, where $\tau$ is tangential friction force, $\mu$ the friction coefficient and $N$ the normal force.[^R0321]
- Surface pressure: $p = N/A$, where $A$ is the contact area.[^R0321]
- Friction force: $F_f = \mu F_n$, where $F_f$ is friction force and $F_n$ normal force.[^R0353]
- Coefficient as ratio: $\mu = S/N$, where $S$ is tangential friction force and $N$ normal force.[^R0455]
- Friction stress: $\tau_F = \mu|\sigma_N|$, where $\sigma_N$ is normal stress.[^R0555]

# Practical guidance
- Because a constant coefficient is imprecise in metal forming, the coefficient should be treated as an approximation; the notes indicate it may need to reflect pressure, velocity, temperature and lubrication.[^R0321][^R0353]
- Where rate effects matter (e.g. hydroforming), the constant-coefficient model may not match reality.[^R0486]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [lubrication](/tribology/lubrication.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [partial slip](/tribology/partial-slip.md)
- [wear scar](/quality_defects/wear-scar.md)
- [interfacial shear strength](/tribology/interfacial-shear-strength.md)
- [stress singularity at corner](/plasticity/stress-singularity-at-corner.md)
- [stick-slip](/tribology/stick-slip.md)
- [frictional interface stick-slip nonlinearity](/hardening_microstructure/frictional-interface-stick-slip-nonlinearity.md)
- [penalty method contact](/process_design_simulation/penalty-method-contact.md)
- [die shape design optimization](/process_design_simulation/die-shape-design-optimization.md)
- [friction hill](/tribology/friction-hill.md)

[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 2, 8, 9, 10
[^R0024]: A variational method to wear with embedded roughness (2025), p. 3, 5, 6
[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 69, 70, 79, 97
[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 10, 11, 15, 16
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 224
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 29
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 10
[^R0380]: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM (2019), p. 2
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 45, 59
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 352, 353
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 85
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 4, 10, 12, 13
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 15
