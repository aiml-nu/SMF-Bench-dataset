---
type: Operation
title: finite element analysis
description: Finite element analysis is the numerical method that divides a forming workpiece or tool into elements to predict loads, strains, stresses, flow and springback before physical tryout.
tags:
- fea
- numerical simulation
- springback
- mesh
- sheet metal forming
- solver
sources:
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
- id: R0292
  resource: /references/R0292.md
  title: 'Numerical assessment of residual formability in sheet metal products: Towards design for sustainability'
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0398
  resource: /references/R0398.md
  title: Springback in High Strength Anisotropic Steel
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0462
  resource: /references/R0462.md
  title: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Finite element analysis (FEA/FEM) is a numerical simulation method that divides a workpiece or die into discrete elements and solves them as an assembly to predict forming loads, strains, stresses, velocities and flow. It is widely used to replace trial-and-error tooling tests and to predict errors such as springback, thinning, wrinkling and failure before fabrication. Its accuracy depends on element type, mesh size, boundary conditions, solver choice and the material model.

# Key facts

### Role and benefits
- FEM can predict load, velocity, strain rate, strain and stress fields, allowing process design before dies are made [^R0317]
- Virtual FEA simulation has been widely adopted to replace trial-and-error methods based on technician experience in sheet forming [^R0047]
- Simulation before fabrication lets errors be predicted and the design modified early, reducing labour cost and time [^R0360]
- Forming and springback simulation forms the backbone of current compensation in sheet metal forming [^R0084]
- Springback is predicted by simulation and used to drive compensation iterations [^R0072][^R0085]
- Hydroforming simulation is used to predict thinning, wrinkling and failure [^R0499]
- Each forming FE simulation can be prohibitively expensive, which limits reinforcement learning for sheet forming tool paths [^R0274]

### Nonlinearity and solution method
- Metal forming FEM is highly nonlinear due to large strains, anisotropy and changing contact, so analytical solutions are difficult [^R0317]
- Nonlinear analysis is solved iteratively: loads are applied in increments and geometry is updated until equilibrium is reached in the deformed configuration [^R0360]
- Explicit solvers are easier to use for optimization and are more effective for large refined meshes, while implicit solvers need more storage and CPU time [^R0317]
- Most applied sheet forming analysis uses dynamic explicit methods, while static implicit methods are better suited to accurate springback prediction [^R0068]
- A common two-stage approach runs an explicit forming stage followed by an implicit springback stage [^R0398][^R0047]
- Springback was computed implicitly with the full Newton-Raphson method after removing the die, using an isotropic linear elastic model with the forming-stage elastic properties [^R0398]
- A quasi-static implicit model was shown to be accurate: at 10 times real punch speed the kinetic to internal energy ratio stayed below 0.5% [^R0463]

### Accuracy requirements
- Improving FEA accuracy requires a suitable element type, a sufficiently fine mesh, suitable boundary conditions and an accurate plastic deformation model [^R0047]
- Current FE accuracy and reliability do not yet satisfy industrial requirements for springback prediction, partly due to numerical integration and element formulation [^R0085]
- Accuracy for springback depends on algorithms, element formulation and user experience [^R0084]
- Springback simulation with a forming-type mesh and tolerances can give nonphysical predictions, including springback opposite in direction to that observed [^R0068]
- Mesh elements in contact with tooling should be limited to about 5 to 10 degrees of turning angle, roughly 2 to 4 times finer than typical for forming simulation [^R0068]
- Mesh distortion requires remeshing; frequent remeshing improves accuracy at higher computational cost [^R0317]
- Large plastic strains require material laws with appropriate strain hardening, and symmetric models can be reduced to half-models to save time [^R0360]
- Physically based material models that capture the Bauschinger effect and inelastic unloading are preferred for springback [^R0085]
- Commercial solvers piecewise-linearly extrapolate the last two points of an input stress-strain curve, which makes the simulated force nearly flat after maximum force unless the curve is adjusted [^R0072]
- For backward extrusion of AA 6082, FEM metal flow matched the experiment well, but the flow stress in the shear zone had to be reduced by 20% from compression test data to reach agreement [^R0317]

### Element types and meshing used in studies
- The blank was modelled with 768 Hughes-Liu shell elements, 128 along the length and 6 across the width, with 5 through-thickness integration points [^R0398]
- Rubber-tool forming tests were simulated in Abaqus/2019 with 8-node biquadratic plane strain quadrilateral elements with reduced integration, about 103,716 elements after a mesh-independence study [^R0274]
- Forming tests were also simulated in Abaqus/2019, plane strain, with CPE8R elements, to build training datasets [^R0274]
- Die solid meshes used second-order tetrahedral elements (10 nodes instead of 4) to improve surface description and stress accuracy [^R0147][^R0402]
- Die-to-blank element length ratio at the contact interface must be below one (about 1:2) for contact pressure to converge; ratios of one or more gave erratic results [^R0463]

### Specific applications
- Bending simulation: normal longitudinal stresses are highest in the bent-up region at the fully loaded stage, and residual stresses after unloading are localized there [^R0397]
- In steel sheet bending, the sheet core stays elastic while outer fibres yield at the fully loaded stage; higher yield strength gives much higher von Mises stress, which drops significantly after punch backing [^R0397]
- DENT specimens were simulated in LS-DYNA with von Mises plasticity MAT_24 and an averaged measured hardening curve; symmetry conditions and a y-direction constraint were applied with prescribed displacement on the upper edge and a 50 mm gauge length [^R0056]
- Iterative FE simulations in ABAQUS, ANSYS and MARC were used to trace measured force-elongation curves in inverse identification [^R0072]
- Reformability can be mapped element by element by post-processing a FE forming simulation with the REFORMAP code; a quarter model of a rectangular deep drawn part was simulated with an analytical forming limit prediction [^R0292]
- Die component stresses: principal stresses in die components under punch and stripping loads were obtained from FE analysis for life prediction [^R0402]
- Tool-chip interface (TCT) temperature and pressure were estimated with a 2D FE model in DEFORM using measured COF and bulge-test flow stress, with heat transfer coefficient 11 kW/(m2 K) and emissivity 0.95 for the sheet and 0.7 for the tools [^R0462]
- Hydroforming is harder to simulate than stamping because of fluid pressure, rubber diaphragms and combined axial force and fluid pressure in tube forming; fluid pressure is usually assumed hydrostatic and uniform, and continuum elements are preferred because they capture thickness deformation [^R0499]
- Simulations generate training data for learned plasticity models and for RVE-based machine learning; implicit static FEA of heterogeneous RVEs under periodic boundary conditions produced the training outputs, but data are useful only if RVE simulations are accurate and efficient enough [^R0299]

# Practical guidance
- Use a suitable element type, a sufficiently fine mesh (about 5 to 10 degrees turning angle at tool contact), suitable boundary conditions and an accurate plastic model [^R0047][^R0068]
- For springback, prefer implicit static analysis after an explicit forming stage and avoid forming-type meshes without checking the sign and size of predicted springback [^R0068][^R0398]
- Keep die-to-blank element length ratio below about 1:2 at contact [^R0463]
- Adjust input stress-strain curves at high strain when using commercial solvers to avoid a flat simulated force [^R0072]
- Validate predictions against tests; for example, reduce shear-zone flow stress if needed to match experiment [^R0317]

# Related concepts

- [springback](/springback_residual/springback.md)
- [artificial neural network](/process_design_simulation/artificial-neural-network.md)
- [contact pressure](/tribology/contact-pressure.md)
- [yield function](/plasticity/yield-function.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [virtual crack extension method](/process_design_simulation/virtual-crack-extension-method.md)
- [double edge notched tensile test](/testing_characterisation/double-edge-notched-tensile-test.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [integration point](/process_design_simulation/integration-point.md)
- [shell element](/process_design_simulation/shell-element.md)
- [inverse method](/testing_characterisation/inverse-method.md)

[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 1
[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 4, 5
[^R0068]: Springback (2006), p. 12, 13, 14
[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 6, 7, 8, 9
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 6
[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 1, 2
[^R0147]: Topology Optimization of a Stamping Die (2006), p. 64
[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 5, 8
[^R0292]: Numerical assessment of residual formability in sheet metal products: Towards design for sustainability (2016), p. 4
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 1, 2, 5, 6
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 222, 231, 233, 234, 235, 369, 374
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 5, 7, 8
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 85, 92
[^R0398]: Springback in High Strength Anisotropic Steel (2000), p. 2, 3, 5
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 223
[^R0462]: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT) (2008), p. 7, 8
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 6, 7
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 11
