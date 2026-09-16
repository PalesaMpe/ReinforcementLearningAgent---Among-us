# Among Us: Reinforcement Learning

A reinforcement learning project inspired by the multi-agent game **Among Us**, developed to explore how an agent can learn to make decisions based on their role in a simulated environment.

The project implements a **Q-learning agent** that interacts with a simulated spaceship environment, observes its state, selects actions, receives rewards, and updates its Q-values based on the outcome.

## Overview

The objective of the project is to investigate reinforcement learning in a multi-agent game environment.

The environment is inspired by the roles and interactions found in *Among Us*, where an agent can operate as either a **Crewmate** or an **Imposter**.

### Agent Objectives

**Crewmate**

* Complete tasks
* Fix sabotage
* Discover the Imposter
* Report eliminated bodies

**Imposter**

* Eliminate Crewmates
* Fake tasks
* Sabotage the environment
* Delay the completion of tasks

## Reinforcement Learning Environment

The game environment represents a spaceship in which the reinforcement learning agent interacts with other players and game events.

The agent follows the reinforcement learning loop:

```text
        ┌──────────────┐
        │ Environment  │
        └──────┬───────┘
               │
               │ State
               ▼
        ┌──────────────┐
        │     Agent    │
        └──────┬───────┘
               │
               │ Action
               ▼
        ┌──────────────┐
        │ Environment  │
        └──────┬───────┘
               │
               │ Reward + New State
               ▼
        ┌──────────────┐
        │  Q-Table     │
        └──────────────┘
```

## State Representation

The agent's state is represented using information about the current game situation.

The state incorporates:

* **Role** (Crewmate or Imposter)
* **Suspicion level**
* **Nearby player**
* **Location**
* **Game event**

These variables provide the agent with information that can be used to determine which action to take.

## Action Space

Depending on the agent's role and current state, available actions include:

* Move to the next room
* Call a meeting
* Report a body
* Complete or fake tasks
* Sabotage
* Eliminate a Crewmate

The selected action changes the state of the environment and can result in a reward or penalty.

## Q-Learning

The project uses **Q-learning**, a model-free reinforcement learning algorithm.

The agent maintains a Q-table containing values associated with:

```text
State → Action → Q-value
```

The Q-value represents the expected usefulness of taking a particular action from a particular state.

During interaction with the environment, the agent:

1. Observes the current state.
2. Selects an action.
3. Performs the action in the environment.
4. Receives a reward.
5. Observes the resulting state.
6. Updates the corresponding Q-value.

The Q-table is represented using state indices and actions.

## Reinforcement Learning Environment

The game environment represents a spaceship in which the reinforcement learning agent interacts with other players and game events.

The agent observes the current state of the environment and selects an action based on its learned Q-values. The resulting interaction produces a reward and a new state, allowing the agent to update its knowledge over time.

```text
        ┌──────────────┐
        │ Environment  │
        └──────┬───────┘
               │
             State
               │
               ▼
        ┌──────────────┐
        │     Agent    │
        └──────┬───────┘
               │
             Action
               │
               ▼
        ┌──────────────┐
        │ Environment  │
        └──────┬───────┘
               │
        Reward + New State
               │
               ▼
        ┌──────────────┐
        │   Q-Values   │
        └──────────────┘
```

Separate Q-tables, one for imposter and one for crewmate, can be saved to a `.npy` file during training and loaded again when running the agent.

```text
Train → save file.npy
Run   → load file.npy
```

## Technologies

* **Python**
* **NumPy**
* **Pygame**
* **Pathfinding**
* **Q-Learning**
* **Reinforcement Learning**

## Problem Domain

The project uses the game mechanics of *Among Us* as a simulation environment for exploring decision-making by agents.

The original project explored the application of this type of environment to scenarios involving **insider fraud in the South African financial sector**, using the game environment as an abstraction for interactions between trusted and malicious agents.

## Learning Objectives

* Reinforcement learning concepts
* Q-learning
* State representation
* Action spaces
* Reward-based learning
* Agent/environment interaction
* Q-table implementation

## Future Improvements

Potential extensions to the project include:

* The removal of dummy agents to shift into multi-agents 
* Improving agent behaviour and decision-making
* Work on improving pathfinding
