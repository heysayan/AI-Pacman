# AI-Pacman Project: Complete Educational Guide

## Table of Contents
1. [Project Overview](#project-overview)
2. [Project Structure](#project-structure)
3. [Getting Started](#getting-started)
4. [How the Game Works](#how-the-game-works)
5. [AI Algorithms Explained](#ai-algorithms-explained)
6. [Code Architecture](#code-architecture)
7. [Running Different Scenarios](#running-different-scenarios)
8. [Understanding the Implementation](#understanding-the-implementation)
9. [Advanced Topics](#advanced-topics)
10. [Tips and Best Practices](#tips-and-best-practices)

---

## Project Overview

### What is This Project?

This is an educational AI project based on UC Berkeley's Pacman AI Projects (Fall 2016). It implements the classic Pacman game as a testbed for various artificial intelligence algorithms, including:

- **Search Algorithms** - Finding paths through mazes
- **Multi-Agent Systems** - Making decisions when opponents are present
- **Reinforcement Learning** - Learning optimal behavior through trial and error
- **Probabilistic Inference** - Tracking hidden objects using noisy observations

The project contains **68 Python files** with over **15,000 lines of code**, organized into three main homework assignments that progressively build AI concepts.

### Educational Purpose

Each homework teaches fundamental AI concepts:
- **HW1**: Search algorithms (DFS, BFS, UCS, A*)
- **HW2**: Adversarial search (Minimax, Alpha-Beta, Expectimax)
- **HW3**: Reinforcement learning (Value Iteration, Q-Learning)
- **Bonus**: Probabilistic inference (Bayesian tracking)

---

## Project Structure

```
AI-Pacman/
├── README.md                    # Project introduction
├── .gitignore                   # Git configuration
└── Pacman/
    ├── hw1-search/              # Search algorithms assignment
    │   ├── pacman.py            # Main game engine (663 lines)
    │   ├── search.py            # Search algorithm implementations (242 lines)
    │   ├── searchAgents.py      # Search agents and problems (627 lines)
    │   ├── game.py              # Game state and rules (643 lines)
    │   ├── util.py              # Data structures (Stack, Queue, etc.)
    │   ├── graphicsDisplay.py   # Visual rendering
    │   ├── layout.py            # Maze layout parser
    │   ├── ghostAgents.py       # Ghost AI behaviors
    │   ├── layouts/             # 37 maze configurations
    │   ├── Project1.html        # Assignment specification
    │   └── commands.txt         # Example commands
    │
    ├── hw2-multiagent/          # Adversarial search assignment
    │   ├── multiAgents.py       # Minimax, Alpha-Beta, Expectimax (329 lines)
    │   ├── pacman.py            # Game engine
    │   ├── documentation.pdf    # Comprehensive guide
    │   ├── layouts/             # 10 test layouts
    │   └── [supporting files]
    │
    └── hw3-reinforcement/       # Reinforcement learning assignment
        ├── reinforcement/       # Q-learning and value iteration
        │   ├── valueIterationAgents.py   # MDP solver (112 lines)
        │   ├── qlearningAgents.py        # Q-learning (232 lines)
        │   ├── mdp.py                    # MDP interface (68 lines)
        │   ├── learningAgents.py         # Base learning classes
        │   ├── gridworld.py              # Grid MDP environment
        │   ├── crawler.py                # Robot simulation
        │   └── featureExtractors.py      # Feature engineering
        │
        └── inference/           # Ghostbusters bonus project
            ├── inference.py             # Probabilistic tracking (590 lines)
            ├── busters.py               # Ghostbusters game variant
            ├── bustersAgents.py         # Ghost hunting agents
            └── distanceCalculator.py    # Maze distance utilities
```

### Key Files Explained

| File | Purpose |
|------|---------|
| `pacman.py` | Main entry point; runs the game loop and coordinates all components |
| `search.py` | Implements DFS, BFS, UCS, and A* search algorithms |
| `searchAgents.py` | Defines search problems (corners, food collection, etc.) |
| `multiAgents.py` | Adversarial search agents for playing against ghosts |
| `qlearningAgents.py` | Reinforcement learning agents that learn from experience |
| `game.py` | Core game mechanics, rules, and state management |
| `util.py` | Essential data structures (Stack, Queue, PriorityQueue, Counter) |
| `graphicsDisplay.py` | Graphical rendering of the game |
| `layout.py` | Parses maze files and creates game layouts |

---

## Getting Started

### Prerequisites

- **Python 2.x** (legacy codebase)
- **Standard library only** (no external packages needed)
- **Optional**: Tkinter for graphical display

### Running Your First Game

Navigate to any homework directory and run:

```bash
cd Pacman/hw1-search/
python pacman.py
```

This launches Pacman in the default maze. Use arrow keys to control Pacman manually.

### Running with AI Agents

#### Example 1: BFS Search Agent
```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
```
- `-l mediumMaze`: Use the medium maze layout
- `-p SearchAgent`: Use the search agent
- `-a fn=bfs`: Use breadth-first search

#### Example 2: A* Search Agent
```bash
python pacman.py -l bigMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic -z .5
```
- `-a fn=astar,heuristic=manhattanHeuristic`: Use A* with Manhattan distance heuristic
- `-z .5`: Zoom out to 50% (useful for large mazes)

#### Example 3: Minimax Agent (Multi-Agent)
```bash
cd ../hw2-multiagent/
python pacman.py -p MinimaxAgent -l minimaxClassic -a depth=4
```
- `-p MinimaxAgent`: Use minimax decision-making
- `-a depth=4`: Look ahead 4 moves

#### Example 4: Q-Learning Agent
```bash
cd ../hw3-reinforcement/reinforcement/
python pacman.py -p PacmanQAgent -x 2000 -n 2010 -l smallGrid
```
- `-p PacmanQAgent`: Use Q-learning agent
- `-x 2000`: Train for 2000 games
- `-n 2010`: Run 2010 total games (last 10 for testing)

### Common Command-Line Options

| Option | Description |
|--------|-------------|
| `-l LAYOUT` | Choose maze layout (tinyMaze, mediumMaze, bigMaze, etc.) |
| `-p AGENT` | Select agent type (SearchAgent, MinimaxAgent, PacmanQAgent, etc.) |
| `-a ARGS` | Pass arguments to agent (fn=bfs, depth=4, etc.) |
| `-z ZOOM` | Set zoom level (0.5 = 50%, 2.0 = 200%) |
| `-q` | Quiet mode (no graphics, faster execution) |
| `-n NUM` | Number of games to play |
| `--frameTime` | Time per frame in seconds (0 = as fast as possible) |
| `-f` | Fix random seed for reproducibility |

---

## How the Game Works

### Game Mechanics

#### Pacman's Objectives
1. **Collect all food dots** (+10 points each)
2. **Avoid ghosts** (they kill Pacman)
3. **Eat power capsules** (makes ghosts scared and edible)
4. **Eat scared ghosts** (+200 points each)
5. **Win by collecting all food** (+500 bonus)

#### Ghost Behavior
- Ghosts chase Pacman using various strategies
- When scared (after capsule eaten), they flee
- If eaten while scared, ghosts respawn in "jail"
- Multiple ghosts create complex adversarial scenarios

#### Scoring System
```
Action                     Points
──────────────────────────────────
Eating food dot            +10
Eating capsule             +10
Eating scared ghost        +200
Winning (all food eaten)   +500
Losing (caught by ghost)   -500
Each time step             -1
```

### Maze Layouts

Layouts are text files (`.lay`) using ASCII art:

```
%%%%%%%         %  = Wall
%  P .%         P  = Pacman start
% %%% %         G  = Ghost start
%G %  %         .  = Food dot
%% o %%         o  = Power capsule
%. %%%%            = Empty space
%%%%%%%
```

**Example Layouts:**
- `tinyMaze.lay` - Simple 7x7 maze for testing
- `mediumMaze.lay` - Standard 20x12 maze
- `bigMaze.lay` - Large 25x35 maze
- `trickySearch.lay` - Challenging optimal path puzzle
- `capsuleClassic.lay` - Traditional Pacman with ghosts and capsules

### Game Loop

The game runs in a continuous loop:

```
1. Initialize
   - Parse layout file
   - Create initial game state
   - Set up display (graphics or text)

2. Main Loop (for each turn):
   a. Pacman chooses action (getAction)
   b. Pacman moves (generateSuccessor)
   c. Each ghost chooses action
   d. Each ghost moves
   e. Check for win/loss conditions
   f. Update score
   g. Update display

3. Game Over
   - Display final score
   - Show statistics (if multiple games)
```

---

## AI Algorithms Explained

### HW1: Search Algorithms

Search algorithms find paths from start to goal in a maze.

#### 1. Depth-First Search (DFS)

**File**: `Pacman/hw1-search/search.py:76-118`

**How it works**:
- Uses a **Stack** (Last-In-First-Out)
- Explores as deep as possible before backtracking
- Not optimal (doesn't find shortest path)

**Algorithm**:
```python
frontier = Stack()
frontier.push((start_state, []))  # (state, path)
visited = []

while frontier not empty:
    state, path = frontier.pop()

    if state is goal:
        return path

    if state not in visited:
        visited.add(state)
        for successor in get_successors(state):
            new_path = path + [action]
            frontier.push((successor, new_path))
```

**When to use**: When any solution is acceptable, memory is limited, or you want to explore deeply.

#### 2. Breadth-First Search (BFS)

**File**: `Pacman/hw1-search/search.py:120-145`

**How it works**:
- Uses a **Queue** (First-In-First-Out)
- Explores all neighbors before going deeper
- **Optimal** for unweighted graphs (finds shortest path by steps)

**Algorithm**:
```python
frontier = Queue()
frontier.push((start_state, []))
visited = []

while frontier not empty:
    state, path = frontier.pop()  # Gets oldest item

    if state is goal:
        return path  # Guaranteed shortest path

    if state not in visited:
        visited.add(state)
        for successor in get_successors(state):
            new_path = path + [action]
            frontier.push((successor, new_path))
```

**When to use**: When you need the shortest path and all actions have equal cost.

#### 3. Uniform Cost Search (UCS)

**File**: `Pacman/hw1-search/search.py:147-185`

**How it works**:
- Uses a **PriorityQueue** ordered by total path cost
- Always expands the cheapest path first
- **Optimal** for weighted graphs (finds minimum cost path)

**Algorithm**:
```python
frontier = PriorityQueue()
frontier.push((start_state, [], 0), priority=0)  # (state, path, cost)
visited = []

while frontier not empty:
    state, path, cost = frontier.pop()  # Gets lowest cost item

    if state is goal:
        return path  # Guaranteed minimum cost

    if state not in visited:
        visited.add(state)
        for successor, action, step_cost in get_successors(state):
            new_cost = cost + step_cost
            new_path = path + [action]
            frontier.push((successor, new_path, new_cost), priority=new_cost)
```

**When to use**: When actions have different costs and you need the cheapest path.

#### 4. A* Search

**File**: `Pacman/hw1-search/search.py:194-234`

**How it works**:
- Uses a **PriorityQueue** ordered by f(n) = g(n) + h(n)
  - g(n) = cost so far (like UCS)
  - h(n) = estimated cost to goal (heuristic)
- **Optimal** if heuristic is admissible (never overestimates)
- Much faster than UCS due to informed search

**Algorithm**:
```python
frontier = PriorityQueue()
frontier.push((start_state, [], 0), priority=heuristic(start))

while frontier not empty:
    state, path, g_cost = frontier.pop()

    if state is goal:
        return path

    if state not in visited:
        visited.add(state)
        for successor, action, step_cost in get_successors(state):
            g_new = g_cost + step_cost
            h_new = heuristic(successor)
            f_new = g_new + h_new  # Total estimated cost
            frontier.push((successor, path + [action], g_new), priority=f_new)
```

**Common Heuristics**:
- **Manhattan Distance**: `|x1 - x2| + |y1 - y2|` (good for grid worlds)
- **Euclidean Distance**: `sqrt((x1-x2)² + (y1-y2)²)` (straight-line distance)

**When to use**: When you have a good heuristic and need optimal paths efficiently.

#### Search Problems

The project defines several search problems:

**PositionSearchProblem**:
- **Goal**: Reach a specific (x, y) position
- **State**: Current position
- **Actions**: North, South, East, West

**CornersProblem**:
- **Goal**: Visit all four corners of the maze
- **State**: (position, visited_corners_tuple)
- **Challenge**: Much larger state space

**FoodSearchProblem**:
- **Goal**: Collect all food dots
- **State**: (position, food_grid)
- **Heuristic**: Maximum distance between remaining food pairs

---

### HW2: Multi-Agent Adversarial Search

When ghosts are actively trying to catch Pacman, we need algorithms that consider opponents' moves.

#### 1. Reflex Agent

**File**: `Pacman/hw2-multiagent/multiAgents.py:21-96`

**How it works**:
- Evaluates immediate successor states (one move ahead)
- No planning, just reacts to current situation
- Fast but not very smart

**Evaluation factors**:
```python
score = game_score
score -= 2 * distance_to_closest_food
score -= 10 * number_of_food_remaining
score -= 1000 if ghost_distance <= 1 else 0
return score
```

**When to use**: When speed is critical or the environment is too complex for planning.

#### 2. Minimax Agent

**File**: `Pacman/hw2-multiagent/multiAgents.py:128-177`

**How it works**:
- Assumes ghosts play optimally (worst-case for Pacman)
- Builds a game tree of depth `d`
- Alternates between max layers (Pacman) and min layers (ghosts)

**Algorithm**:
```python
def minimax(state, depth, agent):
    if depth == 0 or state.is_terminal():
        return evaluation_function(state)

    if agent == PACMAN:  # Max layer
        max_value = -infinity
        for action in state.get_legal_actions(PACMAN):
            successor = state.generate_successor(PACMAN, action)
            value = minimax(successor, depth, FIRST_GHOST)
            max_value = max(max_value, value)
        return max_value

    else:  # Min layer (ghost)
        min_value = +infinity
        for action in state.get_legal_actions(agent):
            successor = state.generate_successor(agent, action)
            next_agent = agent + 1
            if next_agent == num_agents:  # All ghosts moved
                next_agent = PACMAN
                depth -= 1
            value = minimax(successor, depth, next_agent)
            min_value = min(min_value, value)
        return min_value
```

**Tree Structure** (depth=2, 1 ghost):
```
        MAX (Pacman)
       /    |    \
     MIN   MIN   MIN  (Ghost)
    / | \ / | \ / | \
   MAX MAX ... MAX   (Pacman)
   Eval scores...
```

**When to use**: When opponents are skilled and you need robust decisions.

#### 3. Alpha-Beta Pruning

**File**: `Pacman/hw2-multiagent/multiAgents.py:179-222`

**How it works**:
- Optimization of minimax
- Prunes branches that can't affect the final decision
- Same result as minimax, but much faster

**Key idea**:
- Alpha (α): Best value MAX can guarantee so far
- Beta (β): Best value MIN can guarantee so far
- If β ≤ α, prune remaining branches

**Pruning example**:
```
     MAX (α=-∞)
    /    \
  MIN     MIN
  / \     / \
 3   ?   ?   ?

After finding 3, MAX knows it can get at least 3.
If the second MIN finds a value ≤ 3, we can stop
exploring that branch.
```

**When to use**: Same as minimax, but when you need better performance (can search deeper).

#### 4. Expectimax Agent

**File**: `Pacman/hw2-multiagent/multiAgents.py:224-266`

**How it works**:
- Models ghosts as random or suboptimal
- Instead of MIN layers, uses EXPECTED VALUE layers
- Computes average of successor values weighted by probability

**Algorithm**:
```python
def expectimax(state, depth, agent):
    if depth == 0 or state.is_terminal():
        return evaluation_function(state)

    if agent == PACMAN:  # Max layer
        max_value = -infinity
        for action in state.get_legal_actions(PACMAN):
            successor = state.generate_successor(PACMAN, action)
            value = expectimax(successor, depth, FIRST_GHOST)
            max_value = max(max_value, value)
        return max_value

    else:  # Chance layer (ghost)
        actions = state.get_legal_actions(agent)
        probability = 1.0 / len(actions)  # Uniform distribution
        expected_value = 0
        for action in actions:
            successor = state.generate_successor(agent, action)
            next_agent = agent + 1
            if next_agent == num_agents:
                next_agent = PACMAN
                depth -= 1
            value = expectimax(successor, depth, next_agent)
            expected_value += probability * value
        return expected_value
```

**When to use**: When opponents are random or suboptimal (more realistic for weak AI).

#### 5. Better Evaluation Function

**File**: `Pacman/hw2-multiagent/multiAgents.py:268-327`

The evaluation function is crucial for all these agents. A better evaluation function considers:

```python
def better_evaluation(state):
    score = state.get_score()  # Current game score

    # Food distances (closer is better)
    food_list = state.get_food().as_list()
    if food_list:
        closest_food = min(manhattan_distance(pacman_pos, food) for food in food_list)
        score += 10.0 / closest_food

    # Ghost distances
    for ghost in state.get_ghost_states():
        distance = manhattan_distance(pacman_pos, ghost.get_position())
        if ghost.scared_timer > 0:  # Ghost is scared
            score += 200.0 / (distance + 1)  # Chase it!
        else:  # Ghost is dangerous
            if distance < 2:
                score -= 500  # Too close!
            else:
                score += distance  # Farther is better

    # Capsules (power-ups)
    score += 100 * len(state.get_capsules())

    return score
```

---

### HW3: Reinforcement Learning

Instead of planning ahead, reinforcement learning agents learn from experience.

#### 1. Value Iteration

**File**: `Pacman/hw3-reinforcement/reinforcement/valueIterationAgents.py`

**How it works**:
- **Offline planning** for Markov Decision Processes (MDPs)
- Computes optimal value for every state
- Uses Bellman update equation

**MDP Components**:
- **States (S)**: All possible situations
- **Actions (A)**: Possible moves in each state
- **Transitions P(s'|s,a)**: Probability of reaching s' from s via action a
- **Rewards R(s,a,s')**: Immediate reward for transition
- **Discount γ**: How much we value future rewards (0 to 1)

**Bellman Equation**:
```
V(s) = max_a Σ P(s'|s,a) [R(s,a,s') + γ·V(s')]
```

**Algorithm**:
```python
# Initialize
for all states s:
    V(s) = 0

# Iterate
for iteration in range(num_iterations):
    for each state s:
        for each action a:
            Q(s,a) = Σ P(s'|s,a) [R(s,a,s') + γ·V(s')]
        V(s) = max_a Q(s,a)

# Extract policy
for each state s:
    π(s) = argmax_a Q(s,a)
```

**Example** (GridWorld):
```
Start state: (0,0)
Goal state: (3,3) with reward +100
Each step costs -1

After value iteration:
  85  90  95  100
  80  85  90   95
  75  80  85   90
  70  75  80   85

Optimal policy (arrows show best action):
  →   →   →   G
  ↑   ↑   ↑   ↑
  ↑   ↑   ↑   ↑
  ↑   ↑   ↑   ↑
```

**When to use**: When you have a complete model of the environment (know P and R).

#### 2. Q-Learning

**File**: `Pacman/hw3-reinforcement/reinforcement/qlearningAgents.py:21-142`

**How it works**:
- **Model-free**: Doesn't need to know P or R
- Learns from experience (trial and error)
- Gradually updates Q-values based on observed transitions

**Q-Value**: Expected total reward for taking action `a` in state `s` and acting optimally thereafter.

**Update Rule**:
```
Q(s,a) ← (1-α)·Q(s,a) + α·[R + γ·max_a' Q(s',a')]
       └─ old value ┘   └─ learned value ─────┘

where:
  α = learning rate (0 to 1)
  R = immediate reward
  γ = discount factor
  s' = next state
```

**Algorithm**:
```python
# Initialize
for all state-action pairs (s,a):
    Q(s,a) = 0

# Learning loop
for each episode:
    s = initial_state
    while not terminal:
        # Choose action (ε-greedy)
        if random() < ε:
            a = random_action()
        else:
            a = argmax_a Q(s,a)

        # Take action, observe result
        s', R = take_action(s, a)

        # Update Q-value
        sample = R + γ·max_a' Q(s',a')
        Q(s,a) ← (1-α)·Q(s,a) + α·sample

        # Move to next state
        s = s'
```

**Exploration vs Exploitation**:
- **Exploration**: Try random actions to discover environment (ε = 0.05 means 5% random)
- **Exploitation**: Use current knowledge to maximize reward
- **ε-greedy**: With probability ε explore, otherwise exploit

**Parameters**:
- **Learning rate (α)**: How quickly to update values (typical: 0.1-0.5)
- **Discount (γ)**: Importance of future rewards (typical: 0.9-0.99)
- **Exploration (ε)**: Probability of random action (typical: 0.05-0.1)

**When to use**: When you don't have a model and must learn from interaction.

#### 3. Approximate Q-Learning

**File**: `Pacman/hw3-reinforcement/reinforcement/qlearningAgents.py:177-231`

**Problem**: Regular Q-learning stores a value for every (state, action) pair. For large state spaces (like Pacman), this is infeasible.

**Solution**: Represent Q-values as a linear combination of features.

**Formula**:
```
Q(s,a) = w₁·f₁(s,a) + w₂·f₂(s,a) + ... + wₙ·fₙ(s,a)

where:
  f_i(s,a) = feature extractors
  w_i = learned weights
```

**Feature Examples** (Pacman):
- f₁ = bias (always 1)
- f₂ = 1 if action eats food, else 0
- f₃ = distance to closest food
- f₄ = number of ghosts 1-step away
- f₅ = 1 if action eats ghost, else 0

**Weight Update Rule**:
```
For each feature i:
  difference = (R + γ·V(s')) - Q(s,a)
  w_i ← w_i + α·difference·f_i(s,a)
```

**Algorithm**:
```python
# Initialize weights
for all features i:
    w_i = 0

# Learning loop
for each episode:
    s = initial_state
    while not terminal:
        # Choose action
        a = argmax_a Q(s,a)  # Q computed from features

        # Take action
        s', R = take_action(s, a)

        # Compute difference
        difference = (R + γ·max_a' Q(s',a')) - Q(s,a)

        # Update weights
        for each feature i:
            w_i += α·difference·f_i(s,a)

        s = s'
```

**Advantages**:
- Generalizes to unseen states
- Much less memory than tabular Q-learning
- Can use domain knowledge through feature design

**When to use**: When state space is too large for tabular methods.

---

### Bonus: Probabilistic Inference (Ghostbusters)

**File**: `Pacman/hw3-reinforcement/inference/inference.py`

**Problem**: Track invisible ghosts using noisy distance sensors.

**Approach**: Bayesian inference

#### Exact Inference

**Belief Distribution**: Probability that ghost is in each position.

**Algorithm**:
```python
# Initialize (uniform distribution)
for all positions p:
    belief(p) = 1 / num_positions

# Time update (ghost moves)
for all positions p:
    new_belief(p) = Σ belief(p') · P(p|p')
                    old positions

# Observation update (sensor reading)
for all positions p:
    belief(p) = belief(p) · P(observation|p)
belief = normalize(belief)
```

**Example**:
```
Initial belief (4x4 grid, uniform):
0.06 0.06 0.06 0.06
0.06 0.06 0.06 0.06
0.06 0.06 0.06 0.06
0.06 0.06 0.06 0.06

After observing distance=3 from Pacman at (0,0):
0.15 0.12 0.08 0.04
0.12 0.10 0.07 0.03
0.08 0.07 0.05 0.02
0.04 0.03 0.02 0.01

Ghost most likely near (0,0) matching distance=3.
```

#### Particle Filtering

For multiple ghosts, exact inference becomes too expensive. Use particles instead.

**Particle**: A hypothesis about ghost position.

**Algorithm**:
```python
# Initialize
particles = []
for i in range(num_particles):
    particles.append(random_position())

# Time update (ghost moves)
new_particles = []
for particle in particles:
    new_position = sample_from_transition(particle)
    new_particles.append(new_position)

# Observation update (resample based on weights)
weights = []
for particle in new_particles:
    weight = P(observation|particle)
    weights.append(weight)

particles = resample(new_particles, weights)
```

**When to use**: When exact inference is too slow (many ghosts, large mazes).

---

## Code Architecture

### Core Design Principles

1. **Separation of Concerns**
   - Game engine separate from AI algorithms
   - Display separate from game logic
   - Problem definitions separate from search algorithms

2. **Object-Oriented Design**
   - Abstract base classes for extensibility
   - Inheritance for code reuse
   - Polymorphism for flexibility

3. **Plugin Architecture**
   - Easy to add new agents
   - Easy to add new layouts
   - Easy to add new search problems

### Key Classes and Interfaces

#### Agent Interface

**File**: `game.py`

```python
class Agent:
    def __init__(self, index=0):
        self.index = index  # 0 for Pacman, 1+ for ghosts

    def get_action(self, state):
        """
        Returns the action the agent will take.
        Must be overridden by subclasses.
        """
        raise NotImplementedError
```

**Implementations**:
- `SearchAgent` - Uses search algorithms
- `MinimaxAgent` - Uses minimax search
- `QLearningAgent` - Uses reinforcement learning
- `KeyboardAgent` - Takes input from user

#### GameState Class

**File**: `game.py`

```python
class GameState:
    """
    Complete game state including:
    - Food grid (2D boolean array)
    - Agent positions and directions
    - Capsule positions
    - Score
    - Wall positions
    """

    def get_legal_actions(self, agent_index=0):
        """Returns legal actions for agent"""

    def generate_successor(self, agent_index, action):
        """Returns new state after action"""

    def get_score(self):
        """Returns current score"""

    def is_win(self):
        """Returns True if Pacman won"""

    def is_lose(self):
        """Returns True if Pacman lost"""
```

#### SearchProblem Interface

**File**: `search.py`

```python
class SearchProblem:
    """
    Abstract class for search problems.
    """

    def get_start_state(self):
        """Returns the start state"""
        raise NotImplementedError

    def is_goal_state(self, state):
        """Returns True if state is a goal"""
        raise NotImplementedError

    def get_successors(self, state):
        """
        Returns list of (successor, action, cost) tuples
        """
        raise NotImplementedError

    def get_cost_of_actions(self, actions):
        """Returns total cost of action sequence"""
        raise NotImplementedError
```

**Implementations**:
- `PositionSearchProblem` - Navigate to (x,y)
- `CornersProblem` - Visit all corners
- `FoodSearchProblem` - Collect all food

#### MDP Interface

**File**: `mdp.py`

```python
class MarkovDecisionProcess:
    """
    Abstract class for MDPs.
    """

    def get_states(self):
        """Returns all states"""

    def get_start_state(self):
        """Returns start state"""

    def get_possible_actions(self, state):
        """Returns available actions"""

    def get_transition_states_and_probs(self, state, action):
        """Returns list of (nextState, prob) tuples"""

    def get_reward(self, state, action, nextState):
        """Returns reward for transition"""

    def is_terminal(self, state):
        """Returns True if terminal state"""
```

### Data Structures (util.py)

#### Stack
```python
class Stack:
    def push(self, item):
        """Add item to top"""

    def pop(self):
        """Remove and return top item"""

    def is_empty(self):
        """Returns True if empty"""
```

**Used by**: DFS

#### Queue
```python
class Queue:
    def push(self, item):
        """Add item to end"""

    def pop(self):
        """Remove and return front item"""

    def is_empty(self):
        """Returns True if empty"""
```

**Used by**: BFS

#### PriorityQueue
```python
class PriorityQueue:
    def push(self, item, priority):
        """Add item with priority"""

    def pop(self):
        """Remove and return lowest priority item"""

    def is_empty(self):
        """Returns True if empty"""

    def update(self, item, priority):
        """Update item's priority if lower"""
```

**Used by**: UCS, A*, minimax with evaluation

#### Counter
```python
class Counter(dict):
    """
    Dictionary with default value 0.
    Useful for counting and tracking values.
    """

    def __getitem__(self, key):
        """Returns self[key] or 0 if not present"""

    def argMax(self):
        """Returns key with highest value"""

    def total_count(self):
        """Returns sum of all values"""

    def normalize(self):
        """Makes values sum to 1"""
```

**Used by**: Q-learning (Q-values), belief distributions, feature weights

---

## Running Different Scenarios

### Search Examples

#### Finding Path with DFS
```bash
cd Pacman/hw1-search/
python pacman.py -l tinyMaze -p SearchAgent -a fn=dfs
```

#### Finding Shortest Path with BFS
```bash
python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
```

#### Finding Optimal Path with A*
```bash
python pacman.py -l bigMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic
```

#### Solving Corners Problem
```bash
python pacman.py -l mediumCorners -p SearchAgent -a fn=astar,prob=CornersProblem,heuristic=cornersHeuristic
```

#### Solving Food Collection Problem
```bash
python pacman.py -l trickySearch -p SearchAgent -a fn=astar,prob=FoodSearchProblem,heuristic=foodHeuristic
```

### Multi-Agent Examples

#### Reflex Agent (Fast)
```bash
cd ../hw2-multiagent/
python pacman.py -p ReflexAgent -l testClassic
```

#### Minimax Agent (Depth 2)
```bash
python pacman.py -p MinimaxAgent -l minimaxClassic -a depth=2
```

#### Alpha-Beta Agent (Depth 4, Faster)
```bash
python pacman.py -p AlphaBetaAgent -l smallClassic -a depth=4
```

#### Expectimax Agent (Random Ghosts)
```bash
python pacman.py -p ExpectimaxAgent -l minimaxClassic -a depth=3
```

#### Testing Better Evaluation
```bash
python pacman.py -p AlphaBetaAgent -l openClassic -a depth=2,evalFn=better
```

#### Multiple Games for Statistics
```bash
python pacman.py -p MinimaxAgent -l openClassic -a depth=2 -n 10 -q
```
This runs 10 games quickly (no graphics) and shows average score.

### Reinforcement Learning Examples

#### Value Iteration on GridWorld
```bash
cd ../hw3-reinforcement/reinforcement/
python gridworld.py -a value -i 100
```

Interactive GridWorld where you can:
- See value iteration in action
- Press arrow keys to move manually
- Compare with optimal policy

#### Q-Learning on GridWorld
```bash
python gridworld.py -a q -k 100
```
- `-k 100`: Run 100 episodes

#### Q-Learning for Pacman (Training)
```bash
python pacman.py -p PacmanQAgent -n 2010 -x 2000 -l smallGrid
```
- `-n 2010`: Total games
- `-x 2000`: Training games (first 2000)
- Last 10 games are testing (no exploration)

#### Approximate Q-Learning
```bash
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumGrid
```

#### Crawler Robot
```bash
python crawler.py
```
Interactive robot that learns to crawl using Q-learning.

### Ghostbusters Examples

#### Exact Inference (Single Ghost)
```bash
cd ../inference/
python busters.py -p BasicAgentAA -l smallHunt
```

#### Particle Filtering (Multiple Ghosts)
```bash
python busters.py -p ParticleAgent -l bigHunt -n 10
```

#### Greedy Bustersagent
```bash
python busters.py -p GreedyBustersAgent -l trickyHunt -n 10 --frameTime=0
```

---

## Understanding the Implementation

### How Search Agents Work

#### Step-by-Step: BFS Agent

1. **Game starts**
   - `SearchAgent` is created
   - `SearchAgent.registerInitialState(state)` is called

2. **Search runs once**
   ```python
   def registerInitialState(self, state):
       # Get the search problem
       problem = PositionSearchProblem(state, goal=(1,1))

       # Run search algorithm
       self.actions = bfs(problem)  # Returns list of actions

       # Actions: ['North', 'North', 'East', 'East', ...]
   ```

3. **Each turn**
   ```python
   def getAction(self, state):
       # Pop next action from precomputed list
       action = self.actions[0]
       self.actions = self.actions[1:]
       return action
   ```

Search runs **once** at the start, then Pacman follows the precomputed path.

### How Multi-Agent Search Works

#### Step-by-Step: Minimax Agent

1. **Pacman's turn**
   - `MinimaxAgent.getAction(state)` called

2. **Build game tree**
   ```python
   def getAction(self, state):
       legal_actions = state.getLegalActions(0)  # Pacman is agent 0

       best_action = None
       best_value = -infinity

       for action in legal_actions:
           successor = state.generateSuccessor(0, action)
           value = minimax(successor, self.depth, 1)  # Ghost's turn

           if value > best_value:
               best_value = value
               best_action = action

       return best_action
   ```

3. **Recursive minimax**
   ```python
   def minimax(state, depth, agent):
       if depth == 0 or state.isWin() or state.isLose():
           return self.evaluationFunction(state)

       if agent == 0:  # Pacman (MAX)
           return max_value(state, depth)
       else:  # Ghost (MIN)
           return min_value(state, depth, agent)
   ```

Minimax runs **every turn** to choose best action.

### How Q-Learning Works

#### Step-by-Step: Training

1. **Initialization**
   ```python
   Q = Counter()  # All Q-values start at 0
   alpha = 0.2    # Learning rate
   gamma = 0.8    # Discount factor
   epsilon = 0.05 # Exploration rate
   ```

2. **Episode loop**
   ```python
   for episode in range(2000):  # Training episodes
       state = initial_state

       while not state.isWin() and not state.isLose():
           # Choose action (ε-greedy)
           if random() < epsilon:
               action = random.choice(legal_actions)
           else:
               action = argmax(Q[(state, a)] for a in legal_actions)

           # Take action
           next_state, reward = take_action(state, action)

           # Update Q-value
           sample = reward + gamma * max(Q[(next_state, a)])
           Q[(state, action)] = (1-alpha)*Q[(state, action)] + alpha*sample

           state = next_state
   ```

3. **Testing**
   ```python
   for episode in range(10):  # Test episodes
       epsilon = 0  # No exploration
       # Use learned Q-values greedily
   ```

### How Components Connect

#### Complete Flow (Multi-Agent Game)

```
1. main() in pacman.py
   ├─ Reads command-line arguments
   ├─ Loads layout from file
   ├─ Creates agents (Pacman, ghosts)
   ├─ Creates GameState
   └─ Calls runGames()

2. runGames()
   ├─ Creates Display (graphics or text)
   ├─ For each game:
   │  ├─ Calls game.run()
   │  └─ Collects statistics
   └─ Prints results

3. game.run()
   ├─ For each turn:
   │  ├─ For Pacman:
   │  │  ├─ agent.getAction(state)
   │  │  ├─ state.generateSuccessor(0, action)
   │  │  └─ Rules check (food eaten, ghost collision)
   │  │
   │  ├─ For each ghost:
   │  │  ├─ agent.getAction(state)
   │  │  ├─ state.generateSuccessor(i, action)
   │  │  └─ Rules check
   │  │
   │  ├─ display.update(state)
   │  └─ Check win/lose
   │
   └─ Return final state

4. agent.getAction(state)
   └─ For SearchAgent:
      └─ Return next action from precomputed path

   └─ For MinimaxAgent:
      ├─ For each legal action:
      │  ├─ Generate successor state
      │  └─ Evaluate with minimax
      └─ Return best action

   └─ For QLearningAgent:
      ├─ If training: ε-greedy selection
      ├─ If testing: greedy selection
      ├─ Update Q-value (if training)
      └─ Return action
```

---

## Advanced Topics

### Creating Custom Layouts

Create a `.lay` file in the `layouts/` directory:

```
%%%%%%%%%%%%
%P   .  . %
% %%% %% %%
% %      G%
% %%%% %%%%
%. .    o %
%%%%%%%%%%%%
```

Run with:
```bash
python pacman.py -l myLayout
```

### Creating Custom Heuristics

For A* search, implement a heuristic function:

```python
def myHeuristic(state, problem):
    """
    state: current position (x, y)
    problem: the search problem

    Returns: estimated cost to goal (must be admissible)
    """
    position = state
    goal = problem.goal

    # Example: Manhattan distance
    return abs(position[0] - goal[0]) + abs(position[1] - goal[1])
```

**Requirements**:
- Must be **admissible** (never overestimate true cost)
- Ideally **consistent** (h(n) ≤ cost(n, n') + h(n'))
- Higher values = faster search (but must remain admissible)

### Creating Custom Search Problems

Implement the SearchProblem interface:

```python
class MySearchProblem(SearchProblem):
    def __init__(self, gameState):
        self.startState = gameState.getPacmanPosition()
        self.walls = gameState.getWalls()
        # ... initialize other fields

    def getStartState(self):
        return self.startState

    def isGoalState(self, state):
        # Define what counts as a goal
        return state == some_condition

    def getSuccessors(self, state):
        successors = []
        for action in [Directions.NORTH, Directions.SOUTH,
                       Directions.EAST, Directions.WEST]:
            x, y = state
            dx, dy = Actions.directionToVector(action)
            nextx, nexty = int(x + dx), int(y + dy)
            if not self.walls[nextx][nexty]:
                nextState = (nextx, nexty)
                cost = 1
                successors.append((nextState, action, cost))
        return successors
```

### Creating Custom Agents

Inherit from `Agent` and implement `getAction`:

```python
class MyAgent(Agent):
    def getAction(self, state):
        legal = state.getLegalActions(self.index)

        # Your decision-making logic here
        # ...

        return chosen_action
```

For learning agents, also implement:
```python
def observeTransition(self, state, action, nextState, reward):
    """Called after each action during training"""
    # Update your learned model here
```

### Creating Custom Features (Approximate Q-Learning)

```python
class MyFeatureExtractor(FeatureExtractor):
    def getFeatures(self, state, action):
        features = util.Counter()

        successor = state.generateSuccessor(0, action)

        features["bias"] = 1.0
        features["eats-food"] = 1.0 if self.foodEaten(state, action) else 0.0
        features["closest-food"] = self.closestFood(successor)
        features["ghosts-nearby"] = self.ghostsNearby(successor)
        # ... more features

        return features
```

**Good features**:
- Capture important aspects of the state
- Are normalized (similar scales)
- Are relatively fast to compute

---

## Tips and Best Practices

### Performance Optimization

1. **Use quiet mode for batch testing**
   ```bash
   python pacman.py -p MyAgent -n 100 -q
   ```

2. **Disable graphics for speed**
   ```bash
   python pacman.py -p MyAgent --frameTime=0 -q
   ```

3. **Use smaller mazes for debugging**
   ```bash
   python pacman.py -l tinyMaze  # instead of bigMaze
   ```

4. **Profile your code**
   ```python
   import cProfile
   cProfile.run('expensive_function()')
   ```

### Debugging Strategies

1. **Print debug information**
   ```python
   def getAction(self, state):
       print("Current position:", state.getPacmanPosition())
       print("Legal actions:", state.getLegalActions(0))
       # ...
   ```

2. **Use visual debugging**
   - Run with graphics to see agent behavior
   - Use small mazes to make problems obvious

3. **Test components independently**
   ```python
   # Test your heuristic
   problem = FoodSearchProblem(gameState)
   h = foodHeuristic(gameState.getPacmanPosition(), problem)
   print("Heuristic value:", h)
   ```

4. **Check search tree depth**
   ```python
   def minimax(self, state, depth, agent):
       print("Depth:", depth, "Agent:", agent)
       # ...
   ```

### Common Pitfalls

1. **Heuristic not admissible**
   - Always underestimate or equal true cost
   - Test with known optimal solutions

2. **Forgetting to check terminal states**
   ```python
   if state.isWin() or state.isLose():
       return self.evaluationFunction(state)
   ```

3. **Wrong depth accounting in minimax**
   - Decrease depth only after all agents move
   - Not after each agent

4. **Not exploring enough in Q-learning**
   - Keep epsilon > 0 during training
   - Use separate training and test episodes

5. **Inefficient data structures**
   - Use PriorityQueue, not list.sort()
   - Use Counter, not nested dictionaries

### Testing Your Code

1. **Unit tests**
   ```python
   def test_heuristic():
       # Test cases
       assert myHeuristic(start, problem) >= 0
       assert myHeuristic(goal, problem) == 0
   ```

2. **Regression tests**
   - Save good agent's game results
   - Compare new versions against baseline

3. **Comparative testing**
   ```bash
   # Compare two agents
   python pacman.py -p Agent1 -n 100 -q
   python pacman.py -p Agent2 -n 100 -q
   ```

4. **Edge cases**
   - Empty maze
   - Already at goal
   - No valid actions

### Best Practices

1. **Code organization**
   - Keep functions short and focused
   - Use helper functions for clarity
   - Comment complex logic

2. **Variable naming**
   ```python
   # Good
   manhattan_distance = abs(x1 - x2) + abs(y1 - y2)

   # Bad
   d = abs(x1 - x2) + abs(y1 - y2)
   ```

3. **Efficiency**
   - Precompute when possible
   - Cache expensive calculations
   - Avoid redundant computations

4. **Documentation**
   - Document assumptions
   - Explain non-obvious logic
   - Include examples in docstrings

---

## Summary

### What You've Learned

This project demonstrates fundamental AI concepts:

1. **Search** - Finding paths through state spaces
   - Uninformed: DFS, BFS, UCS
   - Informed: A* with heuristics

2. **Adversarial Search** - Decision-making with opponents
   - Minimax for optimal play
   - Alpha-Beta for efficiency
   - Expectimax for stochastic opponents

3. **Reinforcement Learning** - Learning from experience
   - Value iteration for known MDPs
   - Q-learning for model-free learning
   - Function approximation for large state spaces

4. **Probabilistic Reasoning** - Handling uncertainty
   - Bayesian inference for tracking
   - Particle filtering for efficiency

### Key Takeaways

1. **Different problems need different algorithms**
   - Known environment + optimal path → A*
   - Adversarial environment → Minimax/Alpha-Beta
   - Unknown environment → Q-Learning

2. **Trade-offs are everywhere**
   - Optimality vs speed (DFS vs BFS)
   - Exploration vs exploitation (ε-greedy)
   - Accuracy vs efficiency (exact vs approximate)

3. **Abstraction enables reuse**
   - Same search algorithm works for many problems
   - Same minimax works for different games
   - Same Q-learning works for different MDPs

4. **Implementation matters**
   - Good data structures improve performance
   - Good heuristics improve search
   - Good features improve learning

### Going Further

Want to extend this project? Try:

1. **New search problems**
   - Multi-goal problems
   - Moving targets
   - Dynamic mazes

2. **Better agents**
   - Deeper search trees
   - Better evaluation functions
   - More sophisticated features

3. **New algorithms**
   - Monte Carlo Tree Search
   - Deep Q-Networks
   - Policy Gradient methods

4. **Competitions**
   - Compete against classmates
   - Optimize for score
   - Optimize for speed

---

## Quick Reference

### Common Commands Cheat Sheet

```bash
# Search
python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
python pacman.py -l bigMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic

# Multi-Agent
python pacman.py -p MinimaxAgent -l minimaxClassic -a depth=4
python pacman.py -p AlphaBetaAgent -l openClassic -a depth=3

# Reinforcement Learning
python pacman.py -p PacmanQAgent -x 2000 -n 2010 -l smallGrid
python gridworld.py -a q -k 100
python crawler.py

# Ghostbusters
python busters.py -p BasicAgentAA -l smallHunt
```

### File Location Quick Reference

| What | Where |
|------|-------|
| Search algorithms | `hw1-search/search.py` |
| Search problems | `hw1-search/searchAgents.py` |
| Minimax agents | `hw2-multiagent/multiAgents.py` |
| Q-learning | `hw3-reinforcement/reinforcement/qlearningAgents.py` |
| Value iteration | `hw3-reinforcement/reinforcement/valueIterationAgents.py` |
| Inference | `hw3-reinforcement/inference/inference.py` |
| Game engine | `pacman.py` (in each hw directory) |
| Game rules | `game.py` |
| Data structures | `util.py` |
| Layouts | `layouts/` subdirectories |

### Algorithm Complexity

| Algorithm | Time | Space | Optimal | Complete |
|-----------|------|-------|---------|----------|
| DFS | O(b^m) | O(bm) | No | Yes* |
| BFS | O(b^d) | O(b^d) | Yes** | Yes |
| UCS | O(b^d) | O(b^d) | Yes | Yes |
| A* | O(b^d) | O(b^d) | Yes*** | Yes |
| Minimax | O(b^m) | O(bm) | Yes | Yes |
| Alpha-Beta | O(b^(m/2)) | O(bm) | Yes | Yes |

*If finite and checks for cycles
**If all actions have equal cost
***If heuristic is admissible

Where:
- b = branching factor
- m = maximum depth
- d = depth of optimal solution

---

## Conclusion

This AI-Pacman project provides hands-on experience with fundamental AI algorithms in an engaging, visual environment. By working through search, adversarial planning, and reinforcement learning, you've encountered the core techniques that power modern AI systems.

The modular codebase allows you to experiment, extend, and truly understand how these algorithms work in practice. Whether you're debugging a heuristic, tuning Q-learning parameters, or designing a better evaluation function, this project offers endless opportunities for learning and exploration.

Happy coding, and may your Pacman always find the optimal path!
