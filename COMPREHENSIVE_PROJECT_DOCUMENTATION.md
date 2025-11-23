# AI Pacman Project - Comprehensive Technical Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [HW1: Search Algorithms](#hw1-search-algorithms)
4. [HW2: Multi-Agent Search](#hw2-multi-agent-search)
5. [HW3: Reinforcement Learning](#hw3-reinforcement-learning)
6. [Core Game Engine](#core-game-engine)
7. [Data Structures](#data-structures)
8. [Utilities and Helper Functions](#utilities-and-helper-functions)
9. [Usage Examples](#usage-examples)
10. [Technical Implementation Details](#technical-implementation-details)

---

## Project Overview

### Introduction
This is an educational AI project from UC Berkeley that implements various artificial intelligence algorithms and techniques through the classic Pacman game. The project is divided into three major homework assignments, each focusing on different AI concepts:

- **HW1**: Search algorithms and path finding
- **HW2**: Adversarial search and multi-agent systems
- **HW3**: Reinforcement learning and probabilistic inference

### Purpose
The project serves as a practical implementation platform for learning fundamental AI concepts including:
- Graph search algorithms (DFS, BFS, UCS, A*)
- Heuristic design and evaluation
- Adversarial game playing (Minimax, Alpha-Beta pruning, Expectimax)
- Markov Decision Processes (MDPs)
- Reinforcement learning (Q-learning, Approximate Q-learning)
- Bayesian inference and particle filtering

### Technology Stack
- **Language**: Python 2.7
- **Graphics**: Tkinter-based custom graphics engine
- **Data Structures**: Custom implementations of Stack, Queue, PriorityQueue
- **Dependencies**: Standard Python libraries (heapq, random, time, sys, inspect)

---

## System Architecture

### Project Structure
```
AI-Pacman/
├── Pacman/
│   ├── hw1-search/          # Search algorithms implementation
│   │   ├── search.py        # Core search algorithms (DFS, BFS, UCS, A*)
│   │   ├── searchAgents.py  # Search-based Pacman agents
│   │   ├── pacman.py        # Main game controller
│   │   ├── game.py          # Game state and rules
│   │   ├── util.py          # Data structures (Stack, Queue, PriorityQueue)
│   │   ├── layout.py        # Maze layout parser
│   │   ├── graphicsDisplay.py # GUI rendering
│   │   └── ...
│   │
│   ├── hw2-multiagent/      # Multi-agent search
│   │   ├── multiAgents.py   # Minimax, Alpha-Beta, Expectimax agents
│   │   ├── pacman.py        # Game controller
│   │   ├── game.py          # Game state management
│   │   └── ...
│   │
│   └── hw3-reinforcement/   # Reinforcement learning
│       ├── inference/       # Bayesian inference and tracking
│       │   ├── inference.py # Exact and approximate inference
│       │   ├── bustersAgents.py # Ghost hunting agents
│       │   └── ...
│       └── reinforcement/   # Q-learning
│           ├── valueIterationAgents.py # Value iteration
│           ├── qlearningAgents.py      # Q-learning implementation
│           ├── featureExtractors.py    # Feature extraction
│           └── ...
└── README.md
```

### Component Interaction
1. **Game Controller** (`pacman.py`): Orchestrates game execution, manages agent turns
2. **Game State** (`game.py`): Maintains current state, legal actions, successors
3. **Agents**: Implement decision-making logic (search, minimax, Q-learning)
4. **Display**: Renders game visually (text or graphics mode)
5. **Layout**: Defines maze structure from text files

---

## HW1: Search Algorithms

### Overview
This module implements uninformed and informed search algorithms to help Pacman navigate mazes, find food, and solve path-planning problems.

### File: search.py

#### 1. SearchProblem Abstract Class
```python
class SearchProblem:
```
**Purpose**: Defines the interface for all search problems

**Key Methods**:
- `getStartState()`: Returns the initial state of the problem
- `isGoalState(state)`: Checks if a state is the goal
- `getSuccessors(state)`: Returns list of (successor, action, cost) triples
- `getCostOfActions(actions)`: Computes total path cost

**Design Pattern**: Template Method pattern - subclasses implement specific problem logic

#### 2. Depth-First Search (DFS)

**Algorithm**: `depthFirstSearch(problem)`

**Description**:
DFS explores as deep as possible along each branch before backtracking. It uses a LIFO (Last-In-First-Out) stack data structure.

**Implementation Details**:
- **Data Structure**: Stack (LIFO)
- **Completeness**: Not complete in infinite state spaces
- **Optimality**: Not optimal - finds any solution, not necessarily shortest
- **Time Complexity**: O(b^m) where b is branching factor, m is maximum depth
- **Space Complexity**: O(bm) - linear space

**Algorithm Flow**:
1. Initialize frontier as a Stack
2. Push start state with empty action list
3. While frontier not empty:
   - Pop state from frontier
   - For each successor:
     - If not visited:
       - Check if goal → return actions
       - Else push to frontier and mark visited

**Key Variables**:
- `Frontier`: Stack holding (state, actions_to_reach_state) tuples
- `Visited`: List of explored states to avoid cycles
- `state`: Current position being explored
- `actions`: Sequence of moves to reach current state

**Use Cases**:
- Memory-constrained environments
- When any solution is acceptable
- Maze solving when path cost doesn't matter

#### 3. Breadth-First Search (BFS)

**Algorithm**: `breadthFirstSearch(problem)`

**Description**:
BFS explores all nodes at depth d before exploring nodes at depth d+1. Uses FIFO (First-In-First-Out) queue.

**Implementation Details**:
- **Data Structure**: Queue (FIFO)
- **Completeness**: Complete - always finds solution if exists
- **Optimality**: Optimal for unit-cost steps
- **Time Complexity**: O(b^d) where d is solution depth
- **Space Complexity**: O(b^d) - can be memory intensive

**Algorithm Flow**:
1. Initialize frontier as Queue
2. Enqueue start state
3. While frontier not empty:
   - Dequeue oldest state
   - For each successor:
     - If not visited:
       - Check if goal → return actions
       - Enqueue and mark visited

**Advantages over DFS**:
- Finds shortest path (in terms of number of steps)
- Won't get stuck in deep paths
- Better for finding nearby solutions

**Use Cases**:
- Finding shortest path in unweighted graphs
- Level-order traversal problems
- When solution is likely to be shallow

#### 4. Uniform Cost Search (UCS)

**Algorithm**: `uniformCostSearch(problem)`

**Description**:
UCS expands nodes in order of increasing path cost. Uses priority queue ordered by cumulative cost g(n).

**Implementation Details**:
- **Data Structure**: PriorityQueue (min-heap)
- **Completeness**: Complete if step costs > 0
- **Optimality**: Optimal - always finds lowest-cost solution
- **Time Complexity**: O(b^(1+C*/ε)) where C* is optimal cost, ε is minimum cost
- **Space Complexity**: O(b^(1+C*/ε))

**Algorithm Flow**:
1. Initialize priority queue
2. Push start state with priority 0
3. While queue not empty:
   - Pop lowest-cost state
   - If goal → return actions
   - For each successor:
     - Calculate cumulative cost
     - Update or insert in queue

**Helper Function**: `_update(Frontier, item, priority)`
- Updates priority if item exists with higher cost
- Inserts new item if not in frontier
- Maintains heap property

**Cost Function**:
- Uses `problem.getCostOfActions(actions)` to compute g(n)
- Considers actual path cost, not just step count

**Use Cases**:
- Non-uniform step costs
- Finding cheapest path
- Route planning with varying costs

#### 5. A* Search

**Algorithm**: `aStarSearch(problem, heuristic=nullHeuristic)`

**Description**:
A* combines UCS with heuristic guidance. Orders nodes by f(n) = g(n) + h(n) where:
- g(n) = actual cost from start to n
- h(n) = heuristic estimate from n to goal

**Implementation Details**:
- **Data Structure**: PriorityQueue ordered by f(n)
- **Completeness**: Complete if heuristic is admissible
- **Optimality**: Optimal if heuristic is admissible and consistent
- **Time Complexity**: Depends on heuristic quality, O(b^d) worst case
- **Space Complexity**: O(b^d)

**Algorithm Flow**:
1. Initialize priority queue
2. Push start with priority = h(start)
3. While queue not empty:
   - Pop lowest f-value state
   - If goal → return actions
   - For each successor:
     - Calculate f = g + h
     - Update or insert in queue

**Heuristic Requirements**:
- **Admissible**: Never overestimate true cost (h(n) ≤ h*(n))
- **Consistent**: h(n) ≤ cost(n,a,n') + h(n') (triangle inequality)

**Heuristic Functions**:
- `nullHeuristic`: Returns 0 (reduces A* to UCS)
- `manhattanHeuristic`: Sum of absolute differences in coordinates
- `euclideanHeuristic`: Straight-line distance

**Performance Optimization**:
- Good heuristic drastically reduces nodes explored
- Trade-off: computation time of h(n) vs nodes expanded

**Use Cases**:
- Path planning with obstacles
- Game AI navigation
- Robotics motion planning

### File: searchAgents.py

#### 1. SearchAgent Class

**Purpose**: General agent that uses search algorithms to plan paths

**Key Methods**:
- `__init__(fn, prob, heuristic)`: Configure search function and problem type
- `registerInitialState(state)`: Execute search at game start
- `getAction(state)`: Return next action from planned path

**Configuration**:
```python
python pacman.py -p SearchAgent -a fn=astar,prob=FoodSearchProblem,heuristic=foodHeuristic
```

#### 2. PositionSearchProblem

**Purpose**: Navigate to specific (x,y) coordinate

**State Representation**: `(x, y)` tuple

**Implementation**:
- `getStartState()`: Pacman's starting position
- `isGoalState(state)`: Check if state == goal position
- `getSuccessors(state)`: Return valid moves (North, South, East, West)

**Cost Function**: Customizable via `costFn` parameter
- Default: Uniform cost (1 per step)
- Can penalize certain regions (e.g., ghost proximity)

#### 3. CornersProblem

**Purpose**: Visit all four corners of maze

**State Representation**: `((x, y), [visited_corners])`
- Position tuple + list of corners visited

**Key Features**:
- Goal: All 4 corners in visited list
- State space: Position × 2^4 corner combinations
- Requires maintaining visited corners in state

**Heuristic Design**:
- Must consider remaining corners
- Can use max/sum of distances to unvisited corners
- Consistency important for optimality

#### 4. FoodSearchProblem

**Purpose**: Eat all food pellets efficiently

**State Representation**: `((x, y), foodGrid)`
- Position + grid showing remaining food

**Challenges**:
- Large state space (position × 2^(number of food))
- Requires sophisticated heuristic
- NP-hard problem (related to TSP)

**Heuristic Approaches**:
- Maze distance to nearest food
- Maximum distance to any food
- Minimum spanning tree of food positions

### Data Structures (util.py)

#### Stack Implementation
```python
class Stack:
    - push(item): Add to top
    - pop(): Remove and return top item
    - isEmpty(): Check if empty
```
**Use**: DFS, backtracking algorithms

#### Queue Implementation
```python
class Queue:
    - push(item): Add to rear
    - pop(): Remove and return front item
    - isEmpty(): Check if empty
```
**Use**: BFS, level-order traversal

#### PriorityQueue Implementation
```python
class PriorityQueue:
    - push(item, priority): Add with priority
    - pop(): Remove and return lowest-priority item
    - update(item, priority): Update existing item's priority
    - isEmpty(): Check if empty
```
**Internal**: Uses Python heapq (min-heap)
**Use**: UCS, A*, Dijkstra's algorithm

---

## HW2: Multi-Agent Search

### Overview
Implements adversarial search algorithms where Pacman must avoid ghosts that actively try to catch him. Introduces game theory and multi-agent decision making.

### File: multiAgents.py

#### 1. ReflexAgent

**Purpose**: Simple reactive agent without planning ahead

**Evaluation Function**: `evaluationFunction(currentGameState, action)`

**Strategy**:
- Evaluate immediate successor state
- Consider food distance and ghost proximity
- Choose action with highest evaluation score

**Implementation Details**:
```python
score = -closestFoodDistance - ghostPenalty + successorScore
```

**Features**:
- Avoids ghosts within distance 1
- Seeks nearby food
- No lookahead - purely reactive
- Fast but suboptimal

#### 2. MinimaxAgent

**Purpose**: Optimal play assuming rational opponents

**Algorithm**: Minimax with depth-limited search

**Core Concept**:
- Pacman (MAX): Maximize score
- Ghosts (MIN): Minimize Pacman's score
- Alternate between MAX and MIN layers

**Implementation**:
```python
def minimax(state, depth, agentIndex):
    if terminal or depth == 0:
        return evaluationFunction(state)

    if agentIndex == 0:  # Pacman's turn (MAX)
        return max(minimax(successor, depth, 1)
                   for successor in getSuccessors(state))
    else:  # Ghost's turn (MIN)
        nextAgent = (agentIndex + 1) % numAgents
        nextDepth = depth - 1 if nextAgent == 0 else depth
        return min(minimax(successor, nextDepth, nextAgent)
                   for successor in getSuccessors(state))
```

**Properties**:
- **Completeness**: Yes (finite depth)
- **Optimality**: Yes (assuming perfect opponent play)
- **Time**: O(b^m) where b = branching factor, m = depth
- **Space**: O(bm)

**Turn Order**:
1. Pacman (agent 0) - MAX
2. Ghost 1 (agent 1) - MIN
3. Ghost 2 (agent 2) - MIN
4. ... all ghosts
5. Back to Pacman, decrement depth

**Depth Management**:
- Depth decrements after all agents have moved (one ply)
- Leaf nodes: depth = 0 or terminal state

#### 3. AlphaBetaAgent

**Purpose**: Minimax optimization using pruning

**Algorithm**: Alpha-Beta Pruning

**Core Concept**:
- α (alpha): Best MAX can guarantee (lower bound)
- β (beta): Best MIN can guarantee (upper bound)
- Prune branches where α ≥ β

**Pruning Rules**:
- At MAX node: if v ≥ β, prune remaining children
- At MIN node: if v ≤ α, prune remaining children
- Update α at MAX nodes: α = max(α, v)
- Update β at MIN nodes: β = min(β, v)

**Implementation**:
```python
def alphabeta(state, depth, agentIndex, alpha, beta):
    if terminal or depth == 0:
        return evaluationFunction(state)

    if agentIndex == 0:  # MAX node
        v = -infinity
        for successor in getSuccessors(state):
            v = max(v, alphabeta(successor, depth, 1, alpha, beta))
            if v >= beta:
                return v  # Beta cutoff
            alpha = max(alpha, v)
        return v
    else:  # MIN node
        v = infinity
        nextAgent = (agentIndex + 1) % numAgents
        nextDepth = depth - 1 if nextAgent == 0 else depth
        for successor in getSuccessors(state):
            v = min(v, alphabeta(successor, nextDepth, nextAgent, alpha, beta))
            if v <= alpha:
                return v  # Alpha cutoff
            beta = min(beta, v)
        return v
```

**Performance Improvement**:
- Best case: O(b^(m/2)) - can search twice as deep
- Worst case: O(b^m) - no better than minimax
- Move ordering crucial for efficiency

**Optimization Techniques**:
- Order moves by evaluation function
- Search most promising moves first
- Maintain killer move heuristics

#### 4. ExpectimaxAgent

**Purpose**: Handle probabilistic opponents

**Algorithm**: Expectimax Search

**Core Concept**:
- Replace MIN nodes with CHANCE nodes
- Compute expected value instead of minimum
- Model opponents as stochastic rather than adversarial

**Implementation**:
```python
def expectimax(state, depth, agentIndex):
    if terminal or depth == 0:
        return evaluationFunction(state)

    if agentIndex == 0:  # MAX (Pacman)
        return max(expectimax(successor, depth, 1)
                   for successor in getSuccessors(state))
    else:  # CHANCE (Ghost)
        successors = getSuccessors(state)
        p = 1.0 / len(successors)  # Uniform distribution
        return sum(p * expectimax(successor, nextDepth, nextAgent)
                   for successor in successors)
```

**When to Use**:
- Unpredictable opponents
- Random or suboptimal agents
- Multiple possible opponent strategies

**Comparison to Minimax**:
- More realistic for imperfect opponents
- Can't use alpha-beta pruning
- Generally requires more computation

#### 5. Evaluation Functions

**Purpose**: Estimate state value for leaf nodes

**Better Evaluation Function**: `betterEvaluationFunction(currentGameState)`

**Key Features to Consider**:
1. **Food**: Distance to nearest food, total food remaining
2. **Ghosts**: Distance to ghosts, scared timer status
3. **Power Pellets**: Capsule locations and availability
4. **Score**: Current game score

**Example Heuristic**:
```python
score = currentScore
score += 1.0 / (closestFoodDistance + 1)
score -= 10 * remainingFoodCount
score -= 100 / (ghostDistance + 1) if not scared else 0
score += 200 / (scaredGhostDistance + 1) if scared else 0
```

**Design Principles**:
- Linear combination of features
- Normalize feature values
- Weight important features higher
- Consider feature interactions

---

## HW3: Reinforcement Learning

### Overview
Implements learning-based agents that improve through experience, including value iteration, Q-learning, and probabilistic inference for ghost tracking.

### Part A: Value Iteration and Q-Learning

#### File: valueIterationAgents.py

##### ValueIterationAgent

**Purpose**: Solve MDPs offline using value iteration

**Markov Decision Process (MDP)**:
- **States** S: Possible world states
- **Actions** A: Available actions
- **Transition** T(s,a,s'): P(s'|s,a) probability
- **Reward** R(s,a,s'): Immediate reward
- **Discount** γ: Future reward discount factor [0,1]

**Value Iteration Algorithm**:
```python
# Initialize V(s) = 0 for all states
V = {s: 0 for s in states}

# Iterate k times
for iteration in range(k):
    V_new = {}
    for state in states:
        if terminal(state):
            V_new[state] = 0
        else:
            # Bellman update
            V_new[state] = max(
                sum(T(state, action, s_prime) *
                    (R(state, action, s_prime) + gamma * V[s_prime])
                    for s_prime in states)
                for action in actions
            )
    V = V_new
```

**Bellman Equation**:
```
V*(s) = max_a Σ_s' T(s,a,s')[R(s,a,s') + γV*(s')]
```

**Policy Extraction**:
```python
π(s) = argmax_a Σ_s' T(s,a,s')[R(s,a,s') + γV*(s')]
```

**Convergence**:
- Values converge to V*(s) as k → ∞
- Bellman updates are contractions
- Convergence rate depends on γ

**Implementation Details**:
- `runValueIteration()`: Execute k iterations
- `computeQValueFromValues(state, action)`: Q-value from V
- `computeActionFromValues(state)`: Best action from V
- `getPolicy(state)`: Return policy π(s)
- `getValue(state)`: Return V(s)

#### File: qlearningAgents.py

##### QLearningAgent

**Purpose**: Learn optimal Q-values through interaction

**Q-Learning Algorithm**:
```python
# Initialize Q(s,a) = 0 for all state-action pairs
Q = defaultdict(lambda: 0)

# For each experience (s, a, r, s'):
alpha = learningRate
gamma = discount
sample = r + gamma * max(Q[s_prime, a_prime] for a_prime in actions)
Q[s, a] = (1 - alpha) * Q[s, a] + alpha * sample
```

**Update Rule**:
```
Q(s,a) ← (1-α)Q(s,a) + α[r + γ max_a' Q(s',a')]
```

**Key Parameters**:
- **α (alpha)**: Learning rate [0,1]
  - High α: Fast learning, high variance
  - Low α: Slow learning, low variance
  - Often decay over time
- **γ (gamma)**: Discount factor [0,1]
  - High γ: Value long-term rewards
  - Low γ: Prefer immediate rewards
- **ε (epsilon)**: Exploration rate [0,1]
  - Probability of random action
  - Balances exploration vs exploitation

**Exploration Strategies**:
1. **ε-greedy**: Random action with probability ε
2. **ε-decay**: Decrease ε over time
3. **Optimistic initialization**: Start Q-values high
4. **UCB**: Upper Confidence Bounds

**Implementation Methods**:
- `getQValue(state, action)`: Return Q(s,a)
- `computeValueFromQValues(state)`: max_a Q(s,a)
- `computeActionFromQValues(state)`: argmax_a Q(s,a)
- `getAction(state)`: ε-greedy action selection
- `update(state, action, nextState, reward)`: Q-learning update

**Convergence**:
- Converges to Q* if:
  - All state-action pairs visited infinitely often
  - Learning rate decays appropriately (Σα = ∞, Σα² < ∞)
- In practice: converge to near-optimal policy

##### ApproximateQAgent

**Purpose**: Q-learning with function approximation

**Motivation**:
- Huge state spaces (Pacman has ~10^7 states)
- Can't store Q-value for every state-action pair
- Use features to generalize

**Linear Function Approximation**:
```
Q(s,a) = w_1·f_1(s,a) + w_2·f_2(s,a) + ... + w_n·f_n(s,a)
       = w · f(s,a)
```

**Feature Vector**: f(s,a) = [f_1(s,a), f_2(s,a), ..., f_n(s,a)]

**Weight Update**:
```python
difference = (r + γ max_a' Q(s',a')) - Q(s,a)
for i in range(n):
    w_i = w_i + alpha * difference * f_i(s,a)
```

**Update Rule**:
```
w_i ← w_i + α[r + γ max_a' Q(s',a') - Q(s,a)]·f_i(s,a)
```

**Feature Engineering**:
Good features capture relevant information:
1. **Distance to nearest food**
2. **Distance to nearest ghost**
3. **Number of remaining food**
4. **Ghost scared timers**
5. **Distance to nearest capsule**

**Example Features** (from `featureExtractors.py`):
- `bias`: Always 1 (intercept term)
- `#-of-ghosts-1-step-away`: Count nearby ghosts
- `closest-food`: 1 / (distance to food)
- `eats-food`: 1 if action eats food

**Advantages**:
- Handles large state spaces
- Generalization to unseen states
- Faster learning with good features

**Challenges**:
- No convergence guarantees
- Feature design is crucial
- Can oscillate or diverge

#### File: analysis.py

**Purpose**: Answer conceptual questions about RL

**Key Questions**:
1. **Noise and Discount**: How do they affect optimal policy?
2. **Living Reward**: Impact on path selection
3. **Crossing the Bridge**: Risk vs reward trade-offs

**Insights**:
- High noise → safer, less direct paths
- Low discount → greedy, short-term thinking
- Negative living reward → seek terminal state quickly
- Positive living reward → avoid terminal state

### Part B: Ghostbusters (Inference)

#### File: inference.py

##### ExactInference

**Purpose**: Track ghost position using Bayes' theorem

**Bayesian Inference**:
```
P(X_t | e_1:t) ∝ P(e_t | X_t) Σ_x_{t-1} P(X_t | x_{t-1}) P(x_{t-1} | e_1:t-1)
```

**Components**:
1. **Prior**: P(X_0) - uniform over legal positions
2. **Transition**: P(X_t | X_{t-1}) - ghost movement model
3. **Observation**: P(e_t | X_t) - noisy distance reading
4. **Belief**: P(X_t | e_1:t) - posterior distribution

**Algorithm Flow**:
```python
def observe(observation):
    # Update belief based on new evidence
    for pos in allPositions:
        P(pos | obs) ∝ P(obs | pos) * P(pos)
    normalize()

def elapseTime():
    # Predict next belief after ghost moves
    newBelief = {}
    for oldPos in allPositions:
        for newPos in getPositionDistribution(oldPos):
            newBelief[newPos] += P(newPos | oldPos) * belief[oldPos]
    belief = newBelief
```

**Observation Model**:
- Noisy Manhattan distance to ghost
- P(reading | distance) from provided distribution
- Farther positions → less likely given reading

**Transition Model**:
- Ghosts move randomly or according to strategy
- Legal moves only (no walls)
- May prefer certain directions

**Complexity**:
- Time: O(|positions|²) per time step
- Space: O(|positions|)
- Exact but expensive for large maps

##### ParticleFilter

**Purpose**: Approximate inference using sampling

**Particle Filtering**:
- Represent belief with N particles (samples)
- Each particle is a ghost position hypothesis
- Particle density approximates probability

**Algorithm**:
```python
# Initialize: N particles uniformly distributed
particles = [random.choice(legalPositions) for _ in range(N)]

# Observe: Reweight and resample
def observe(observation):
    weights = []
    for particle in particles:
        weight = P(observation | particle)
        weights.append(weight)
    # Resample with replacement
    particles = weightedRandomChoice(particles, weights, N)

# Elapse time: Propagate particles forward
def elapseTime():
    newParticles = []
    for particle in particles:
        newPos = sample(transitionModel(particle))
        newParticles.append(newPos)
    particles = newParticles
```

**Advantages**:
- Much faster than exact inference
- Constant time per particle
- Approximation improves with more particles

**Challenges**:
- Particle deprivation: all particles in wrong area
- Need enough particles for accuracy
- Resampling can lose diversity

**Particle Count Trade-off**:
- More particles: Better approximation, slower
- Fewer particles: Faster, less accurate
- Typical: 100-1000 particles

##### JointParticleFilter

**Purpose**: Track multiple ghosts simultaneously

**Joint Distribution**:
- Each particle represents positions of all ghosts
- Particle = (ghost1_pos, ghost2_pos, ..., ghostN_pos)

**Complexity**:
- State space: |positions|^N
- Particle filter keeps it tractable
- N particles ≪ |positions|^N

**Observation Update**:
- Update based on all observations
- Observations are independent given positions
- Weight = ∏ P(obs_i | ghost_i_pos)

**Efficiency Tricks**:
- Observation is for all ghosts, update jointly
- Can factor transition if ghosts move independently
- Elapse time for each ghost separately

#### File: bustersAgents.py

##### GreedyBustersAgent

**Purpose**: Hunt ghosts using belief distributions

**Strategy**:
```python
def chooseAction(gameState):
    # Get belief distributions for all ghosts
    beliefs = [inferenceModule[i].getBeliefDistribution()
               for i in range(numGhosts)]

    # Find most likely position for closest ghost
    target = findMostLikelyGhostPosition(beliefs)

    # Move toward target
    return moveToward(target)
```

**Decision Making**:
1. Identify most certain ghost (highest probability mass)
2. Target most likely position of that ghost
3. Use A* or greedy approach to navigate

---

## Core Game Engine

### File: game.py

#### GameState Class

**Purpose**: Represents complete game state

**State Components**:
- `agentStates`: List of AgentState objects (Pacman + ghosts)
- `food`: Grid of food pellet locations
- `capsules`: List of power pellet positions
- `score`: Current game score
- `_foodEaten`, `_capsuleEaten`: Tracking consumed items
- `_agentMoved`: Movement history

**Key Methods**:
```python
getLegalActions(agentIndex)  # Valid moves for agent
generateSuccessor(agentIndex, action)  # Result of action
getScore()  # Current score
isWin()  # Check win condition
isLose()  # Check lose condition
```

**Immutability**:
- GameState is immutable
- `generateSuccessor` creates new state
- Enables backtracking and tree search

#### AgentState Class

**Components**:
- `configuration`: Position and direction
- `isPacman`: True for Pacman, False for ghosts
- `scaredTimer`: Remaining scared time (for ghosts)

**Ghost Scared State**:
- Triggered by eating power pellet
- Ghosts become edible for fixed time
- Timer counts down each turn

#### Actions and Directions

**Directions**:
- `NORTH`: (0, 1)
- `SOUTH`: (0, -1)
- `EAST`: (1, 0)
- `WEST`: (-1, 0)
- `STOP`: (0, 0)

**Action Effects**:
```python
def directionToVector(direction):
    return {
        NORTH: (0, 1),
        SOUTH: (0, -1),
        EAST: (1, 0),
        WEST: (-1, 0),
        STOP: (0, 0)
    }[direction]
```

#### Grid Class

**Purpose**: 2D boolean grid (walls, food)

**Implementation**:
- List of lists: `self.data[x][y]`
- `width` × `height` dimensions
- Efficient access and modification

**Methods**:
```python
__getitem__((x, y))  # Access cell
copy()  # Deep copy grid
asList()  # List of True cells
count()  # Number of True cells
```

### File: pacman.py

#### Main Game Loop

**Purpose**: Orchestrate game execution

**Game Flow**:
```python
def runGames(layout, pacman, ghosts, display, numGames):
    games = []
    for i in range(numGames):
        game = ClassicGameRules()
        game.process(layout, pacman, ghosts, display)
        games.append(game.state)
    return games
```

**Turn Management**:
```python
# Agents take turns: Pacman, then each ghost
for agent in range(numAgents):
    action = agent.getAction(state)
    state = state.generateSuccessor(agent, action)
    display.update(state)
```

#### ClassicGameRules

**Game Rules**:
1. **Win**: Eat all food
2. **Lose**: Caught by ghost
3. **Score**:
   - +10 per food pellet
   - +200 per ghost eaten
   - +500 for winning
   - -500 for losing
   - -1 per time step (living penalty)

**Special Rules**:
- Eating capsule: ghosts scared for 40 moves
- Scared ghost: Pacman can eat it
- Multiple ghosts can occupy same position

### File: layout.py

#### Layout Class

**Purpose**: Parse and store maze structure

**File Format** (text):
```
%%%%%%%%%%%%
%..........%
%.%%.%%%%%.%
%.%..%...%.%
%.%.%%.%.%.%
%.%.%.....%
%.%%.%%%%%.%
%..........%
%%%%%%%%%%%%
```

**Legend**:
- `%`: Wall
- `.`: Food
- `o`: Capsule (power pellet)
- `P`: Pacman starting position
- `G`: Ghost starting position

**Parsing**:
```python
def processLayoutText(layoutText):
    grid = []
    for y, line in enumerate(layoutText):
        row = []
        for x, char in enumerate(line):
            if char == '%':
                row.append(True)  # Wall
            elif char == '.':
                row.append(False)
                food[x][y] = True
            # ... etc
        grid.append(row)
    return Layout(grid, food, capsules, agentPositions)
```

**Methods**:
```python
getWalls()  # Boolean grid of walls
getFood()  # Boolean grid of food
getCapsules()  # List of capsule positions
isWall(pos)  # Check if position is wall
```

---

## Data Structures

### File: util.py

#### Stack

**Purpose**: LIFO (Last-In-First-Out) data structure

**Operations**:
```python
stack = Stack()
stack.push(item)  # O(1)
item = stack.pop()  # O(1)
isEmpty = stack.isEmpty()  # O(1)
```

**Implementation**: Python list with append/pop

**Use Cases**:
- Depth-First Search
- Recursive algorithm simulation
- Backtracking

#### Queue

**Purpose**: FIFO (First-In-First-Out) data structure

**Operations**:
```python
queue = Queue()
queue.push(item)  # O(1) amortized
item = queue.pop()  # O(n) - inefficient!
isEmpty = queue.isEmpty()  # O(1)
```

**Implementation**: Python list with insert(0)/pop()

**Inefficiency**: `insert(0)` is O(n) in Python
**Better Alternative**: Use `collections.deque` for O(1) operations

**Use Cases**:
- Breadth-First Search
- Level-order traversal
- Shortest path finding

#### PriorityQueue

**Purpose**: Extract minimum (or maximum) priority item efficiently

**Operations**:
```python
pq = PriorityQueue()
pq.push(item, priority)  # O(log n)
item = pq.pop()  # O(log n)
pq.update(item, priority)  # O(n) - finds and updates
isEmpty = pq.isEmpty()  # O(1)
```

**Implementation**: Python heapq (min-heap)

**Internal Structure**:
- Heap: `[(priority, count, item), ...]`
- `count`: Tie-breaker for equal priorities
- Maintains heap property

**Update Method**:
```python
def update(item, priority):
    # Find item in heap
    for index, (p, c, i) in enumerate(heap):
        if i == item:
            if p <= priority:
                return  # Already better
            del heap[index]
            heap.append((priority, c, item))
            heapq.heapify(heap)  # O(n)
            return
    push(item, priority)  # Not found, add it
```

**Use Cases**:
- A* Search
- Uniform Cost Search
- Dijkstra's Algorithm
- Event-driven simulation

#### Counter

**Purpose**: Dictionary with default value 0, supports arithmetic

**Features**:
```python
counter = Counter()
counter['key'] += 1  # Auto-initializes to 0
counter.argMax()  # Key with highest value
counter.normalize()  # Make values sum to 1
counter1 * counter2  # Dot product
counter1 + counter2  # Element-wise sum
```

**Use Cases**:
- Counting occurrences
- Probability distributions
- Feature vectors in ML

**Methods**:
```python
incrementAll(keys, count)  # Add count to multiple keys
totalCount()  # Sum of all values
sortedKeys()  # Keys sorted by value (descending)
normalize()  # Make total = 1 (probability distribution)
divideAll(divisor)  # Scale all values
```

---

## Utilities and Helper Functions

### Distance Functions

#### Manhattan Distance
```python
def manhattanDistance(xy1, xy2):
    return abs(xy1[0] - xy2[0]) + abs(xy1[1] - xy2[1])
```
**Properties**:
- Always admissible on grid (no diagonal moves)
- Fast to compute
- Good heuristic for maze navigation

#### Euclidean Distance
```python
def euclideanDistance(xy1, xy2):
    return ((xy1[0] - xy2[0])**2 + (xy1[1] - xy2[1])**2)**0.5
```
**Properties**:
- Straight-line distance
- Often inadmissible on grid (overestimates)
- Good for continuous spaces

### Random Sampling

#### Sample from Distribution
```python
def sample(distribution, values):
    # Sample one item according to probability distribution
    choice = random.random()
    cumulative = 0
    for prob, value in zip(distribution, values):
        cumulative += prob
        if choice <= cumulative:
            return value
```

**Applications**:
- Particle filter resampling
- Probabilistic agent behavior
- Monte Carlo methods

#### Sample N Items
```python
def nSample(distribution, values, n):
    # Efficiently sample n items
    # Uses sorted random numbers for O(n + m) complexity
```

### Utility Functions

#### Normalize
```python
def normalize(vectorOrCounter):
    total = sum(values)
    return [v / total for v in values]
```
**Purpose**: Convert counts to probabilities

#### Flip Coin
```python
def flipCoin(p):
    return random.random() < p
```
**Purpose**: Bernoulli trial (ε-greedy exploration)

#### Lookup
```python
def lookup(name, namespace):
    # Dynamically import and get class/function by name
```
**Purpose**: Enable command-line agent selection

---

## Usage Examples

### HW1: Search

#### Run Depth-First Search
```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=dfs
```

#### Run A* with Manhattan Heuristic
```bash
python pacman.py -l bigMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic -z 0.5
```

#### Solve Corners Problem
```bash
python pacman.py -l mediumCorners -p AStarCornersAgent -z 0.5
```

#### Find All Food
```bash
python pacman.py -l trickySearch -p AStarFoodSearchAgent
```

### HW2: Multi-Agent

#### Reflex Agent
```bash
python pacman.py -p ReflexAgent -l openClassic -n 10 -q
```

#### Minimax Agent
```bash
python pacman.py -p MinimaxAgent -l minimaxClassic -a depth=4
```

#### Alpha-Beta Pruning
```bash
python pacman.py -p AlphaBetaAgent -l trappedClassic -a depth=3 -n 10 -q
```

#### Expectimax Agent
```bash
python pacman.py -p ExpectimaxAgent -a evalFn=better -l smallClassic -n 30 -q
```

### HW3: Reinforcement Learning

#### Value Iteration
```bash
python gridworld.py -a value -i 100 -k 10
```

#### Q-Learning
```bash
python gridworld.py -a q -k 5000 -n 0.2 -l 0.8 -e 0.1
```

#### Q-Learning Pacman
```bash
python pacman.py -p PacmanQAgent -x 2000 -n 2010 -l smallGrid
```
- `-x 2000`: 2000 training episodes
- `-n 2010`: 2010 total episodes (10 test)

#### Approximate Q-Learning
```bash
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumGrid
```

#### Exact Inference (Ghostbusters)
```bash
python busters.py -p GreedyBustersAgent -l smallHunt -n 10
```

#### Particle Filter
```bash
python busters.py -p BasicAgentAA -a inference=ParticleFilter -n 10
```

---

## Technical Implementation Details

### State Space Complexity

#### Search Problems
- **Position Search**: O(width × height)
- **Corners Problem**: O(width × height × 2^4) = O(16 × positions)
- **Food Search**: O(width × height × 2^(num_food)) - exponential!

#### Game Tree
- **Branching Factor**: ~4 (directions) for Pacman, ~5 for ghosts
- **Depth d**: Full game can be 1000+ plies
- **Tree Size**: O(b^d) - astronomical without pruning

### Optimization Techniques

#### Search Optimization
1. **Closed List**: Track visited states (graph search vs tree search)
2. **Good Heuristics**: Reduce nodes expanded dramatically
3. **Consistent Heuristics**: Enable optimality with graph search

#### Game Tree Optimization
1. **Alpha-Beta Pruning**: Prune subtrees that can't affect decision
2. **Move Ordering**: Examine best moves first for better pruning
3. **Depth Limiting**: Stop at fixed depth, use evaluation function
4. **Transposition Tables**: Cache repeated states
5. **Iterative Deepening**: Start shallow, gradually increase depth

#### RL Optimization
1. **Experience Replay**: Reuse past experiences
2. **Feature Engineering**: Good features → faster learning
3. **Learning Rate Decay**: Start high, decrease over time
4. **ε-Decay**: Explore early, exploit later

### Memory Management

#### State Representation
- Minimize state size
- Use tuples (immutable, hashable) for states
- Share common data structures

#### Garbage Collection
- Python handles automatically
- Large search trees can cause memory pressure
- Clear closed lists when search completes

### Performance Profiling

#### Metrics to Track
1. **Nodes Expanded**: Count of states examined
2. **Search Time**: Wall clock time
3. **Path Cost**: Total cost of solution
4. **Path Length**: Number of steps

#### Bottlenecks
1. **Successor Generation**: Often expensive
2. **Heuristic Computation**: Balance accuracy vs speed
3. **State Hashing**: Use efficient hash functions

---

## Algorithm Comparison

### Search Algorithms

| Algorithm | Complete | Optimal | Time | Space | Best Use Case |
|-----------|----------|---------|------|-------|---------------|
| DFS | No (graphs) | No | O(b^m) | O(bm) | Memory-limited, deep solutions |
| BFS | Yes | Yes* | O(b^d) | O(b^d) | Shallow solutions, unit costs |
| UCS | Yes | Yes | O(b^(C*/ε)) | O(b^(C*/ε)) | Non-uniform costs |
| A* | Yes | Yes** | O(b^d) | O(b^d) | General path-finding |

\* Optimal for unit costs
\** Optimal with admissible heuristic

### Game Algorithms

| Algorithm | Optimal | Time | Space | Handles Chance |
|-----------|---------|------|-------|----------------|
| Minimax | Yes | O(b^m) | O(bm) | No |
| Alpha-Beta | Yes | O(b^(m/2))* | O(bm) | No |
| Expectimax | No | O(b^m) | O(bm) | Yes |

\* Best case with perfect move ordering

### RL Algorithms

| Algorithm | Model-Based | Online/Offline | Handles Large S |
|-----------|-------------|----------------|-----------------|
| Value Iteration | Yes | Offline | No |
| Q-Learning | No | Online | No |
| Approximate Q | No | Online | Yes |

---

## Common Pitfalls and Solutions

### Search Problems

**Problem**: DFS gets stuck in infinite loops
**Solution**: Maintain visited set (graph search)

**Problem**: A* expands many nodes even with heuristic
**Solution**: Design better (more informed) heuristic, ensure consistency

**Problem**: Out of memory in BFS
**Solution**: Use iterative deepening DFS or switch to A*

### Game Playing

**Problem**: Minimax too slow at reasonable depth
**Solution**: Implement alpha-beta pruning, improve evaluation function

**Problem**: Agent plays poorly against random opponents
**Solution**: Use expectimax instead of minimax

**Problem**: Evaluation function causes erratic behavior
**Solution**: Normalize features, balance weights, test incrementally

### Reinforcement Learning

**Problem**: Q-learning not converging
**Solution**: Decrease learning rate, increase exploration, check for bugs

**Problem**: Agent only learns one strategy
**Solution**: Increase ε (exploration), try different initial Q-values

**Problem**: Approximate Q-learning diverges
**Solution**: Reduce learning rate, improve features, add regularization

---

## Extension Ideas

### Advanced Search
1. Implement Bidirectional Search
2. Add Jump Point Search for grid pathfinding
3. Implement Anytime algorithms (ARA*)

### Advanced Game Playing
1. Monte Carlo Tree Search (MCTS)
2. Transposition tables
3. Aspiration windows for alpha-beta

### Advanced RL
1. Deep Q-Networks (DQN)
2. Policy gradient methods
3. Actor-Critic algorithms

---

## References

### Textbook
**Artificial Intelligence: A Modern Approach** by Russell & Norvig
- Chapters 3-4: Search
- Chapter 5: Adversarial Search
- Chapters 17-21: Learning

### UC Berkeley Course
http://ai.berkeley.edu/project_overview.html

### Documentation
- Python heapq: https://docs.python.org/2/library/heapq.html
- Python random: https://docs.python.org/2/library/random.html

---

## Conclusion

This AI Pacman project provides a comprehensive introduction to classical AI algorithms through practical implementation. The progression from search to multi-agent systems to learning mirrors the historical development of AI and covers fundamental concepts that apply to modern AI systems.

**Key Takeaways**:
1. Search algorithms form the foundation of pathfinding and planning
2. Game-playing requires modeling adversaries and uncertainty
3. Reinforcement learning enables agents to improve through experience
4. Good representations (states, features, heuristics) are crucial for performance
5. Trade-offs between optimality, completeness, time, and space are unavoidable

**Skills Developed**:
- Algorithm implementation and analysis
- Data structure design and usage
- Heuristic design and evaluation
- Probabilistic reasoning
- Machine learning fundamentals

This documentation should serve as a comprehensive reference for understanding, implementing, and extending the AI Pacman project.

---

*End of Comprehensive Documentation*
