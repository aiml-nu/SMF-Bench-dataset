---
type: Model
title: finite element method
description: The finite element method is a numerical discretisation approach that solves boundary value and plastic deformation problems, and is the most widely used mesh-based tool for simulating metal and sheet forming.
tags:
- finite element method
- numerical simulation
- sheet metal forming
- springback
- discretisation
- contact
aliases:
- finite-element method
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0380
  resource: /references/R0380.md
  title: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM
- id: R0382
  resource: /references/R0382.md
  title: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0390
  resource: /references/R0390.md
  title: 'Plastic Wrinkling Investigation of Sheet Metal Product Made by Deep Forming Process: A FEM Study'
- id: R0394
  resource: /references/R0394.md
  title: Numerical Prediction of the Spring-Back Behavior of Stamped Metal Sheets
- id: R0396
  resource: /references/R0396.md
  title: Refinement of a material model for springback after press forming
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0495
  resource: /references/R0495.md
  title: Process design for multi-stage stretch forming of aluminium alloy aircraft skin
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The finite element method (FEM) is a numerical discretisation approach that divides a continuum into elements and solves for nodal displacements, with interpolation functions giving the approximate solution between nodes. It has been used in metal forming since the 1970s and is now the main tool for macroscale analysis of plastic deformation. It is the most widely used numerical procedure for simulating sheet metal forming.[^R0353][^R0322][^R0358]

# Key facts

### General formulation
- The method follows four steps: establish physical equations, choose a mathematical formulation suitable for finite elements, discretise spatially (mesh and shape functions) converting PDEs to ordinary equations, then solve the resulting equations.[^R0554]
- Unlike finite-difference methods, which only enforce the equation at nodal points, the finite-element approximation is defined between nodes by assumed interpolation functions.[^R0554]
- For plane problems the method gives approximate solutions that converge from below in strain energy, so displacements and stresses are generally underestimated.[^R0118]
- Convergence is checked by comparing two or more subdivision stages or against exact solutions.[^R0118]
- Finer discretisation generally increases accuracy but computation time rises significantly, so discretisation level must be controlled.[^R0353]
- For a non-constant cross section, a two-element finite-element solution (T2 = Ta - 1.143 phi/k) was closer to the analytical solution than the finite-difference solution (T2 = Ta - 1.095 phi/k) on the same mesh.[^R0554]
- Parallel computing with subdomain decomposition (FETI) is needed for meshes with about a million degrees of freedom.[^R0007]

### Contact and wear
- Surface-based contact methods are limited to cases where the half-plane approximation is valid, whereas FE methods describe bodies of arbitrary shape.[^R0029]
- General FE contact algorithms consist of a contact search step and a step enforcing impenetrability via penalty, Lagrange multiplier or augmented Lagrangian methods.[^R0029]
- Wear simulation with general-purpose FE treats wear as quasi-static, using repeated static steps with updated surface geometry; thermal coupling makes the solution load-history dependent.[^R0029]

### Sheet forming and springback
- FE procedures for sheet forming are classified by whether they use an elastic-plastic or a rigid-plastic material model; large strain formulations use either Eulerian or Lagrangian description.[^R0322]
- Numerical formulations of sheet metal forming are classified as static explicit, static implicit and dynamic explicit.[^R0358]
- Predicted outputs include material flow, stress, deformation, temperature, phase transformation, springback, thickness change and forming forces.[^R0358]
- The accuracy of industrial simulation programs is influenced by the constitutive models and forming limit curve models built into them.[^R0322]
- Sheet forming simulations require anisotropy, work-hardening curve, yield surface and forming limit curve; fracture criteria are needed if parting is modelled.[^R0396]
- Springback accuracy is the most important factor for compensation quality, requiring exact material data, boundary conditions and process parameters.[^R0090]
- FEM-based compensation approaches apply to a wide range of processes but require an enormous amount of time and cost for process design.[^R0087]
- Springback prediction in the reviewed compensation methods relies on incremental FE, and the inverse FE algorithm can be extended to three-dimensional problems but needs considerable time.[^R0087]
- FEM springback for 1 mm and 1.5 mm steel air bending agreed closely with experiments.[^R0397]
- Forming with an explicit dynamic algorithm followed by a static implicit unloading step was used for efficiency.[^R0394]
- In hydroforming and lower arm studies, dynamic effects in explicit methods strongly influenced results, so time and mass scaling factors need careful selection.[^R0488]

### Wrinkling and defects
- FEM is described as the only feasible method to predict wrinkling and similar defects before the real stamping operation, and it needs in-depth knowledge of both stamping technology and FEM.[^R0390]
- Accurate prediction of wrinkling remains a challenge for numerical simulation.[^R0380]
- Predicted critical punch stroke and wrinkle number agreed well with experiments, though FEM wrinkling appeared later and produced fewer wrinkles, partly because the radially generated mesh does not conform to the die shoulder.[^R0382]
- Deep drawing simulation with sufficient element discretisation can show sink marks and waviness.[^R0519]

### Accuracy factors
- Several parameters influence FEM precision: geometric and material parameters, constitutive equations, boundary conditions, and element nature and size.[^R0380]
- Results depend on the material model and process inputs such as tool geometry, material properties, temperature, pressing velocity and lubrication.[^R0396]
- Mesh convergence in a spinning model was reached at about 180 elements around the circumference and 9 integration points through thickness, with simulated maximum axial roller force of 897.9 N versus experiment within 11.3%.[^R0387]

### Related method variants
- Plastic deformation in nonlinear materials can be solved as a mixed stress-displacement first-order system instead of a displacement-based second-order formulation, and a variational multi-scale stabilisation gives mesh-independent and stable convergence.[^R0018]
- Upper bound limit analysis uses a finite element discretisation of velocity space with linear 3-noded triangles and standard isoparametric shape functions.[^R0051]
- The finite element method was used with the Chaboche model for cyclic loading and to compute effective Young's modulus of a two-phase food material with contrast above 1000.[^R0099][^R0007]
- For incremental sheet forming, FE predicts forces, stress behaviour and thinning, with explicit and implicit approaches as the two main categories.[^R0405]

# Practical guidance
- Use explicit time integration when major non-linearities occur during the test.[^R0396]
- Select mesh refinement from the minimum tool radius; for example, r=3 mm gave refinement level 5 (minimum element 0.94 mm) and r=2 mm gave level 6 (minimum element 0.69 mm).[^R0090]
- Choose forming speeds after trials to suppress dynamic effects in explicit simulations; 2 m/s then 1 m/s were used.[^R0394]
- Use Coulomb friction values appropriate to the lubrication: 0.3 represented poorly lubricated drawing in one study, and 0.05 was used in an experimental validation.[^R0308][^R0397]
- Model symmetric processes with a reduced domain, such as a two-dimensional axisymmetric model with one side simulated.[^R0308]

# Related concepts

- [springback](/springback_residual/springback.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [material model](/process_design_simulation/material-model.md)
- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [Lagrangian formulation](/process_design_simulation/lagrangian-formulation.md)
- [eulerian formulation](/process_design_simulation/eulerian-formulation.md)
- [remeshing](/process_design_simulation/remeshing.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [microstructural mechanics](/process_design_simulation/microstructural-mechanics.md)
- [parallel computing](/process_design_simulation/parallel-computing.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 6, 7, 8
[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 11
[^R0029]: Interface modeling: friction and wear (2009), p. 23, 24, 27
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 10, 70
[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 2, 6
[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 4, 5, 7, 10
[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 12
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 4, 6
[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 4, 15
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 2, 11
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 2, 3
[^R0380]: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM (2019), p. 1
[^R0382]: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process (2000), p. 9, 13, 14, 15
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 5, 8, 9
[^R0390]: Plastic Wrinkling Investigation of Sheet Metal Product Made by Deep Forming Process: A FEM Study (2014), p. 1
[^R0394]: Numerical Prediction of the Spring-Back Behavior of Stamped Metal Sheets (2004), p. 1, 4
[^R0396]: Refinement of a material model for springback after press forming (2018), p. 1, 2, 5
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 45, 59, 61, 63
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 280, 284
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 8
[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 2
[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 4, 5, 6, 7, 8, 13
