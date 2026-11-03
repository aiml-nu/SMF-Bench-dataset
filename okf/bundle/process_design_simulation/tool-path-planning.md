---
type: Operation
title: tool path planning
description: Tool path planning determines the sequence of punch locations and stroke values that progressively deform a blank into a free-form target shape in incremental or consecutive sheet forming.
tags:
- tool path
- incremental forming
- reinforcement learning
- LSTM
- generalisation
- sheet metal
aliases:
- toolpath planning
sources:
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tool path planning is the determination of the sequence of punch locations and stroke values that deform a sheet blank progressively into a target shape. It is studied mainly for incremental and free-form forming, including incremental stamping with a rubber tool. The tool path is generated from a 3D model, and its quality governs forming accuracy, forming time and final part delivery quality. [^R0266][^R0274][^R0270]

# Key facts

### Definition and length
- The tool path is the sequence of punch locations and stroke values that transforms the blank into the target workpiece; its length is the total number of punch steps. [^R0266]
- For 25 workpiece variants, tool path lengths ranged from 44 to 63 steps, with most around 52. [^R0266]

### Influence on quality
- Tool path planning has a great influence on forming accuracy and forming time. [^R0270]
- In a workshop-scale process the tool path plan determines the delivery quality of the final product. [^R0274]

### Existing approaches
- In incremental sheet forming, tool path planning has been done manually, by optimisation (response surface with sequential quadratic programming), or by analytical modelling; these approaches are labour intensive or not generalisable to new shapes. [^R0266]
- Reinforcement learning has been used to adjust tool paths in incremental sheet forming, but finite element cost per operation makes it expensive and slow to converge. [^R0274]
- The most common path strategy is the parallel contour strategy, in which the geometry is sliced into horizontal segments and the tool follows these contours. [^R0270]
- Forming paths were generated in Rhino Grasshopper by offsetting surfaces into layers, building 2D curves and discretising them by curvature. [^R0270]

### Learning-based planning and generalisation
- A learned strategy reached a forming goal achievement of 99.87% and a dimension error of about 2% on a completely new 90.2 mm workpiece, and about 1.1% after two supplementary punches at segment junctions. [^R0266]
- Pure reinforcement learning models trained for one target shape produced overly large first-step strokes, causing overpunch when applied to different target shapes, so retraining is needed for each new application. [^R0266]
- Reinforcement learning planners trained on one target shape generally fail to generalise to a completely different target because training data lie along the path to the original target. [^R0266]
- LSTM models learned the optimal tool path of a more complex deformation process when given additional training data. [^R0274]
- LSTM tool path prediction did not match ground truth for a completely different target workpiece absent from training and test data, indicating limited inference ability. [^R0274]
- Proposed future work to improve generalisation to unseen forming patterns is to use algorithms that compare the input workpiece shape to guide the deep learning process. [^R0274]

# Practical guidance
- Add supplementary punches at segment junctions to reduce dimension error (about 2% reduced to about 1.1% in one study). [^R0266]
- Retrain learned planners for each new application, since models trained on one target can overpunch other shapes. [^R0266]

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [reinforcement learning](/process_design_simulation/reinforcement-learning.md)
- [overpunch](/quality_defects/overpunch.md)
- [curvature prediction error](/plasticity/curvature-prediction-error.md)
- [dimension error](/quality_defects/dimension-error.md)
- [forming goal achievement](/process_design_simulation/forming-goal-achievement.md)
- [deep reinforcement learning](/process_design_simulation/deep-reinforcement-learning.md)
- [deep supervised learning](/process_design_simulation/deep-supervised-learning.md)
- [generalisation gap](/process_design_simulation/generalisation-gap.md)
- [geometric accuracy](/quality_defects/geometric-accuracy.md)
- [compensation method](/process_design_simulation/compensation-method.md)
- [free-form stamping](/process_design_simulation/free-form-stamping.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 2, 3, 18, 20, 22, 24
[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 4
[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 5, 13, 39
