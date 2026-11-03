---
type: Operation
title: deep reinforcement learning
description: Learning-based decision-making approach that uses deep reinforcement learning to choose informative experiments, such as punch strokes, for calibrating and falsifying constitutive laws.
tags:
- deep reinforcement learning
- experiment design
- constitutive laws
- q-learning
- sheet metal forming
- policy gradient
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deep reinforcement learning learns an optimal control policy by trial and error, using neural network value or policy approximators. In this knowledge base it is applied to choose punch strokes and to suggest informative tests for calibrating and falsifying constitutive laws. Candidate tests are ranked by their estimated relative value rather than chosen by intuition alone. [^R0266][^R0016]

# Key facts

### Algorithms compared
- Six deep RL algorithms were compared: DQN, Double-DQN and Dueling-DQN (value-based), and A2C, DDPG and PPO (policy-based). [^R0266]
- The problem was framed as a Markov decision process with states S, actions A, reward R, transition probability P and discount ratio gamma. [^R0266]

### Algorithm selection and performance
- Double-DQN was selected because it reduces Q-value overestimation. It learned the tool path with a lower average converged termination step than DQN and Dueling-DQN. [^R0266]
- Q-learning algorithms converged much faster than policy gradient algorithms. PPO needed over 200 thousand training steps, about 20 times longer than Q-learning. [^R0266]
- Heuristic 2 reduced the average termination step from 62 to 37 (about 40%) for the Q-learning algorithms. [^R0266]

### Self-play calibration and falsification
- In a two-player self-play game, one agent generates data to calibrate a model while an adversary finds tests that maximise calibration error. A neural network estimates the value of each policy. [^R0016]

# Equations
- Markov decision process: $M = \langle S, A, R, P, \gamma \rangle$, where $S$ is the set of states, $A$ the actions, $R$ the reward, $P$ the transition probability and $\gamma$ the discount ratio. [^R0266]
- Bellman optimality for the action-value function: $Q^*(s_t,a_t) = E_{s_{t+1}}\left[ r(s_t,a_t) + \gamma \max_{a_{t+1}} Q^*(s_{t+1},a_{t+1}) \right]$, where $Q^*$ is the optimal action value, $r$ the reward, $s_t$ and $a_t$ the state and action at step $t$, and $\gamma$ the discount ratio. [^R0266]
- Dueling decomposition: $Q(s,a) = V(s) + A(s,a)$, where $V(s)$ is the state value and $A(s,a)$ the advantage of action $a$. [^R0266]

# Practical guidance
- Prefer Double-DQN over DQN and Dueling-DQN for learning the tool path, because it reduces Q-value overestimation and converged with a lower average termination step. [^R0266]
- Prefer Q-learning over policy gradient methods when fast convergence matters, since PPO required about 20 times more training steps. [^R0266]

# Related concepts

- [constitutive model calibration](/process_design_simulation/constitutive-model-calibration.md)
- [double deep q-learning](/process_design_simulation/double-deep-q-learning.md)
- [curvature difference distribution (K-graph)](/process_design_simulation/curvature-difference-distribution-k-graph.md)
- [generalisation gap](/process_design_simulation/generalisation-gap.md)
- [deep supervised learning](/process_design_simulation/deep-supervised-learning.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 26, 27
[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 7, 8, 12, 14
