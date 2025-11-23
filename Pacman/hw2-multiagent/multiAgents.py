# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).

# Import the manhattanDistance function for calculating grid distances
from util import manhattanDistance
# Import Directions constants (NORTH, SOUTH, EAST, WEST, STOP)
from game import Directions
# Import random module for stochastic behavior and util for data structures
import random, util

# Import base Agent class that all agents must extend
from game import Agent

# Reflex Agent class - a simple reactive agent that evaluates immediate consequences
class ReflexAgent(Agent):
    """
      A reflex agent chooses an action at each choice point by examining
      its alternatives via a state evaluation function.

      The code below is provided as a guide.  You are welcome to change
      it in any way you see fit, so long as you don't touch our method
      headers.
    """

    # Method to select the best action based on evaluation function
    def getAction(self, gameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {North, South, West, East, Stop}
        """
        # Collect legal moves and successor states
        # Get all legal actions available to Pacman in current state
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        # Evaluate each legal action using the evaluation function
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        # Find the maximum score among all evaluated actions
        bestScore = max(scores)
        # Get indices of all actions that achieved the best score (handle ties)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        # Randomly choose among the best actions to break ties
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"
        #print chosenIndex
        #print legalMoves[chosenIndex]
        # Return the action corresponding to the chosen index
        return legalMoves[chosenIndex]

    # Evaluation function that scores potential actions
    def evaluationFunction(self, currentGameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        # Generate the successor state that results from taking the given action
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        # Get Pacman's new position after the action
        newPos = successorGameState.getPacmanPosition()
        # Get the grid of remaining food in the successor state
        newFood = successorGameState.getFood()
        # Get the states of all ghosts (position, direction, scared status)
        newGhostStates = successorGameState.getGhostStates()
        # Extract the scared timer for each ghost (how long they remain edible)
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]
        #print newPos
        #print newGhostStates[0]
        "*** YOUR CODE HERE ***"
        # Convert food grid to list of (x, y) positions
        foodPos = newFood.asList()
        # Count total number of remaining food pellets
        foodCount = len(foodPos)
        # Initialize minimum distance to food as very large number
        closestDistance = 1e6
        # Iterate through all food positions to find closest one
        for i in xrange(foodCount):
          # Calculate distance to this food plus penalty for total food remaining
          # The foodCount*100 penalty encourages eating food to reduce total count
          distance = manhattanDistance(foodPos[i],newPos) + foodCount*100
          # Update closest distance if this food is nearer
          if distance < closestDistance:
            closestDistance = distance
            closestFood = foodPos
        # If no food remains, set distance to 0 (best case)
        if foodCount == 0 :
          closestDistance = 0
        # Start with negative of closest distance (closer food = higher score)
        score = -closestDistance

        # Check proximity to each ghost
        for i in xrange(len(newGhostStates)):
          # Get the position of ghost i+1 (agent 0 is Pacman)
          ghostPos = successorGameState.getGhostPosition(i+1)
          # If a ghost is very close (distance <= 1), heavily penalize this move
          # This prevents Pacman from moving into positions where ghosts can catch him
          if manhattanDistance(newPos,ghostPos)<=1 :
            score -= 1e6

        # Return the calculated score (higher is better)
        return score #successorGameState.getScore()

# Default evaluation function for adversarial search agents
def scoreEvaluationFunction(currentGameState):
    """
      This default evaluation function just returns the score of the state.
      The score is the same one displayed in the Pacman GUI.

      This evaluation function is meant for use with adversarial search agents
      (not reflex agents).
    """
    # Simply return the current game score as the evaluation
    # Score increases with food eaten, ghosts caught, winning, etc.
    return currentGameState.getScore()

# Base class for multi-agent search algorithms (Minimax, Alpha-Beta, Expectimax)
class MultiAgentSearchAgent(Agent):
    """
      This class provides some common elements to all of your
      multi-agent searchers.  Any methods defined here will be available
      to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

      You *do not* need to make any changes here, but you can if you want to
      add functionality to all your adversarial search agents.  Please do not
      remove anything, however.

      Note: this is an abstract class: one that should not be instantiated.  It's
      only partially specified, and designed to be extended.  Agent (game.py)
      is another abstract class.
    """

    # Constructor to initialize common properties for all multi-agent search agents
    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        # Pacman is always agent index 0 (ghosts are 1, 2, 3, ...)
        self.index = 0 # Pacman is always agent index 0
        # Look up and store the evaluation function by name (allows dynamic selection)
        self.evaluationFunction = util.lookup(evalFn, globals())
        # Store the depth limit for the game tree search (how many plies to look ahead)
        self.depth = int(depth)

# Minimax Agent - implements optimal adversarial search assuming rational opponents
class MinimaxAgent(MultiAgentSearchAgent):
    """
      Your minimax agent (question 2)
    """

    # Main method to get the best action using minimax algorithm
    def getAction(self, gameState):
        """
          Returns the minimax action from the current gameState using self.depth
          and self.evaluationFunction.

          Here are some method calls that might be useful when implementing minimax.

          gameState.getLegalActions(agentIndex):
            Returns a list of legal actions for an agent
            agentIndex=0 means Pacman, ghosts are >= 1

          gameState.generateSuccessor(agentIndex, action):
            Returns the successor game state after an agent takes an action

          gameState.getNumAgents():
            Returns the total number of agents in the game
        """
        "*** YOUR CODE HERE ***"
        # Get total number of agents (Pacman + all ghosts)
        numAgent = gameState.getNumAgents()
        # List to store scores for each possible action at root
        ActionScore = []

        # Helper function to remove 'Stop' action from action list
        # We want Pacman to always move, not stop
        def _rmStop(List):
          return [x for x in List if x != 'Stop']

        # Recursive minimax function that alternates between MAX and MIN layers
        def _miniMax(s, iterCount):
          # Terminal conditions: reached depth limit, won, or lost
          # When terminal, return evaluation of this state
          if iterCount >= self.depth*numAgent or s.isWin() or s.isLose():
            return self.evaluationFunction(s)
          # Ghost's turn (MIN node) - ghosts try to minimize Pacman's score
          if iterCount%numAgent != 0: #Ghost min
            # Initialize result as very large number (will be minimized)
            result = 1e10
            # Try all legal actions for this ghost
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state after ghost takes action
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get value of successor and take minimum
              result = min(result, _miniMax(sdot, iterCount+1))
            return result
          # Pacman's turn (MAX node) - Pacman tries to maximize score
          else: # Pacman Max
            # Initialize result as very small number (will be maximized)
            result = -1e10
            # Try all legal actions for Pacman
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state after Pacman takes action
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get value of successor and take maximum
              result = max(result, _miniMax(sdot, iterCount+1))
              # At root level (iterCount == 0), store score for each action
              if iterCount == 0:
                ActionScore.append(result)
            return result

        # Execute minimax starting from root (current game state)
        result = _miniMax(gameState, 0);
        #print _rmStop(gameState.getLegalActions(0)), ActionScore
        # Return the action that achieved the maximum score
        return _rmStop(gameState.getLegalActions(0))[ActionScore.index(max(ActionScore))]

# Alpha-Beta Agent - optimized minimax with pruning to reduce search space
class AlphaBetaAgent(MultiAgentSearchAgent):
    """
      Your minimax agent with alpha-beta pruning (question 3)
    """

    # Main method to get best action using alpha-beta pruning
    def getAction(self, gameState):
        """
          Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        # Get total number of agents (Pacman + all ghosts)
        numAgent = gameState.getNumAgents()
        # List to store scores for each possible action at root
        ActionScore = []

        # Helper function to remove 'Stop' action from action list
        def _rmStop(List):
          return [x for x in List if x != 'Stop']

        # Recursive alpha-beta function with pruning
        # alpha: best value MAX can guarantee (lower bound for MAX)
        # beta: best value MIN can guarantee (upper bound for MIN)
        def _alphaBeta(s, iterCount, alpha, beta):
          # Terminal conditions: depth limit reached, won, or lost
          if iterCount >= self.depth*numAgent or s.isWin() or s.isLose():
            return self.evaluationFunction(s)
          # Ghost's turn (MIN node) - minimize Pacman's score
          if iterCount%numAgent != 0: #Ghost min
            # Initialize result as very large number
            result = 1e10
            # Try each legal action for this ghost
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get value and take minimum
              result = min(result, _alphaBeta(sdot, iterCount+1, alpha, beta))
              # Update beta (best value for MIN)
              beta = min(beta, result)
              # Prune if beta < alpha (MAX won't choose this path)
              if beta < alpha:
                break
            return result
          # Pacman's turn (MAX node) - maximize score
          else: # Pacman Max
            # Initialize result as very small number
            result = -1e10
            # Try each legal action for Pacman
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get value and take maximum
              result = max(result, _alphaBeta(sdot, iterCount+1, alpha, beta))
              # Update alpha (best value for MAX)
              alpha = max(alpha, result)
              # At root, store score for each action
              if iterCount == 0:
                ActionScore.append(result)
              # Prune if beta < alpha (MIN won't choose this path)
              if beta < alpha:
                break
            return result

        # Execute alpha-beta starting from root with initial alpha=-infinity, beta=+infinity
        result = _alphaBeta(gameState, 0, -1e20, 1e20)
        # Return action with maximum score
        return _rmStop(gameState.getLegalActions(0))[ActionScore.index(max(ActionScore))]

        util.raiseNotDefined()

# Expectimax Agent - handles probabilistic/stochastic opponents (not purely adversarial)
class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    # Main method to get best action using expectimax algorithm
    def getAction(self, gameState):
        """
          Returns the expectimax action using self.depth and self.evaluationFunction

          All ghosts should be modeled as choosing uniformly at random from their
          legal moves.
        """
        "*** YOUR CODE HERE ***"
        # Get total number of agents (Pacman + all ghosts)
        numAgent = gameState.getNumAgents()
        # List to store scores for each possible action at root
        ActionScore = []

        # Helper function to remove 'Stop' action from action list
        def _rmStop(List):
          return [x for x in List if x != 'Stop']

        # Recursive expectimax function: MAX for Pacman, EXPECTATION for ghosts
        def _expectMinimax(s, iterCount):
          # Terminal conditions: depth limit reached, won, or lost
          if iterCount >= self.depth*numAgent or s.isWin() or s.isLose():
            return self.evaluationFunction(s)
          # Ghost's turn (CHANCE node) - compute expected value over random actions
          # Instead of assuming worst case (MIN), assume uniform random choice
          if iterCount%numAgent != 0: #Ghost min
            # List to store scores of all possible successor states
            successorScore = []
            # Try each legal action for this ghost
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state after ghost takes action
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get value of successor
              result = _expectMinimax(sdot, iterCount+1)
              # Add to list of successor scores
              successorScore.append(result)
            # Compute average (expected value) assuming uniform distribution
            # Each action has probability 1/n where n = number of legal actions
            averageScore = sum([ float(x)/len(successorScore) for x in successorScore])
            return averageScore
          # Pacman's turn (MAX node) - maximize expected score
          else: # Pacman Max
            # Initialize result as very small number
            result = -1e10
            # Try each legal action for Pacman
            for a in _rmStop(s.getLegalActions(iterCount%numAgent)):
              # Generate successor state after Pacman takes action
              sdot = s.generateSuccessor(iterCount%numAgent,a)
              # Recursively get expected value and take maximum
              result = max(result, _expectMinimax(sdot, iterCount+1))
              # At root level, store score for each action
              if iterCount == 0:
                ActionScore.append(result)
            return result

        # Execute expectimax starting from root
        result = _expectMinimax(gameState, 0);
        # Return action with maximum expected score
        return _rmStop(gameState.getLegalActions(0))[ActionScore.index(max(ActionScore))]

        util.raiseNotDefined()

# Advanced evaluation function that considers multiple game state features
def betterEvaluationFunction(currentGameState):
    """
      Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
      evaluation function (question 5).

      DESCRIPTION: This evaluation function combines multiple features:
      - Base game score
      - Distance to ghosts (avoid normal ghosts, chase scared ghosts)
      - Distance to nearest food (seek food)
      - Distance to capsules (seek power pellets)
      Uses quadratic rewards/penalties for ghost proximity
    """
    "*** YOUR CODE HERE ***"

    # Helper function to calculate score contribution from ghosts
    def _scoreFromGhost(gameState):
      # Initialize ghost score component
      score = 0
      # Iterate through all ghost states
      for ghost in gameState.getGhostStates():
        # Calculate Manhattan distance from Pacman to this ghost
        disGhost = manhattanDistance(gameState.getPacmanPosition(), ghost.getPosition())
        # If ghost is scared (edible), add positive score for being close
        if ghost.scaredTimer > 0:
          # Quadratic reward for proximity to scared ghost (hunting bonus)
          # max(8 - disGhost, 0) gives higher reward for closer ghosts
          score += pow(max(8 - disGhost, 0), 2)
        # If ghost is dangerous, subtract score for being close
        else:
          # Quadratic penalty for proximity to dangerous ghost (safety)
          # max(7 - disGhost, 0) gives higher penalty for closer ghosts
          score -= pow(max(7 - disGhost, 0), 2)
      return score

    # Helper function to calculate score contribution from food
    def _scoreFromFood(gameState):
      # List to store inverse distances to all food pellets
      disFood = []
      # Iterate through all remaining food positions
      for food in gameState.getFood().asList():
        # Use inverse distance: closer food = higher value
        disFood.append(1.0/manhattanDistance(gameState.getPacmanPosition(), food))
      # Return maximum inverse distance (prioritize nearest food)
      if len(disFood)>0:
        return max(disFood)
      else:
        return 0

    # Helper function to calculate score contribution from capsules (power pellets)
    def _scoreFromCapsules(gameState):
      # List to store weighted inverse distances to capsules
      score = []
      # Iterate through all remaining capsules
      for Cap in gameState.getCapsules():
        # Use weighted inverse distance: capsules are valuable (weight=50)
        score.append(50.0/manhattanDistance(gameState.getPacmanPosition(), Cap))
      # Return maximum weighted distance (prioritize nearest capsule)
      if len(score) > 0:
        return max(score)
      else:
        return 0

    # Helper function for end-game suicide scenario (not currently used)
    def _suicide(gameState):
      # Calculate penalty for being close to ghosts in losing situation
      score = 0
      # Find distance to nearest ghost
      disGhost = 1e6
      for ghost in gameState.getGhostStates():
        disGhost = min(manhattanDistance(gameState.getPacmanPosition(), ghost.getPosition()), disGhost)
      # Quadratic penalty for ghost proximity
      score -= pow(disGhost, 2)
      # If game is lost, apply massive penalty
      if gameState.isLose():
        score = 1e6
      return score

    # Start with base game score (food eaten, ghosts caught, etc.)
    score = currentGameState.getScore()
    # Add ghost proximity component (positive for scared, negative for dangerous)
    scoreGhosts = _scoreFromGhost(currentGameState)
    # Add food proximity component (seek nearest food)
    scoreFood = _scoreFromFood(currentGameState)
    # Add capsule proximity component (seek power pellets)
    scoreCapsules = _scoreFromCapsules(currentGameState)
    # Optional end-game suicide logic (commented out)
    #if score < 800 and currentGameState.getNumFood() <= 1 and len(currentGameState.getCapsules()) == 0:
    #  return _suicide(currentGameState)
    #else:
    # Return linear combination of all score components
    return score + scoreGhosts + scoreFood + scoreCapsules

    util.raiseNotDefined()

# Abbreviation - allows using 'better' as shorthand for betterEvaluationFunction
better = betterEvaluationFunction

