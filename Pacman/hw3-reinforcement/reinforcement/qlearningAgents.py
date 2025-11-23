# qlearningAgents.py
# ------------------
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

# Import all game-related classes (Directions, Agent, etc.)
from game import *
# Import base class for reinforcement learning agents
from learningAgents import ReinforcementAgent
# Import feature extraction classes for approximate Q-learning
from featureExtractors import *

# Import modules for randomness, utilities, and mathematical operations
import random,util,math

# Q-Learning Agent: learns optimal Q-values through trial and error
class QLearningAgent(ReinforcementAgent):
    """
      Q-Learning Agent

      Functions you should fill in:
        - computeValueFromQValues
        - computeActionFromQValues
        - getQValue
        - getAction
        - update

      Instance variables you have access to
        - self.epsilon (exploration prob)
        - self.alpha (learning rate)
        - self.discount (discount rate)

      Functions you should use
        - self.getLegalActions(state)
          which returns legal actions for a state
    """
    # Constructor: initialize Q-values table
    def __init__(self, **args):
        "You can initialize Q-values here..."
        # Call parent class constructor to set learning parameters
        ReinforcementAgent.__init__(self, **args)

        "*** YOUR CODE HERE ***"
        # Initialize Q-values as Counter (dictionary with default value 0)
        # Key: (state, action) tuple, Value: Q(state, action)
        self.QValues = util.Counter()

    # Method to retrieve Q-value for a state-action pair
    def getQValue(self, state, action):
        """
          Returns Q(state,action)
          Should return 0.0 if we have never seen a state
          or the Q node value otherwise
        """
        "*** YOUR CODE HERE ***"
        # Return Q-value for (state, action) pair
        # Counter automatically returns 0.0 for unseen pairs
        return self.QValues[(state, action)]

        util.raiseNotDefined()

    # Compute state value V(s) = max_a Q(s,a)
    def computeValueFromQValues(self, state):
        """
          Returns max_action Q(state,action)
          where the max is over legal actions.  Note that if
          there are no legal actions, which is the case at the
          terminal state, you should return a value of 0.0.
        """
        "*** YOUR CODE HERE ***"
        # Get Q-values for all legal actions from this state
        qvalues = [self.getQValue(state, action) for action in self.getLegalActions(state)]
        # Terminal state: no legal actions, return 0.0
        if not len(qvalues): return 0.0
        # Return maximum Q-value (value of state under optimal policy)
        return max(qvalues)
        #util.raiseNotDefined()

    # Compute best action π(s) = argmax_a Q(s,a)
    def computeActionFromQValues(self, state):
        """
          Compute the best action to take in a state.  Note that if there
          are no legal actions, which is the case at the terminal state,
          you should return None.
        """

        "*** YOUR CODE HERE ***"
        # Get all legal actions in current state
        legalActions = self.getLegalActions(state)
        # Terminal state: no legal actions, return None
        if not len(legalActions):
          return None
        # Initialize best Q-value as very small number
        QValue = -1e10
        # Iterate through all legal actions to find best
        for legalAction in legalActions:
          # Get Q-value for this action
          QValueTemp = self.getQValue(state, legalAction)
          # If this action has higher Q-value, update best action
          if QValueTemp > QValue:
            action = legalAction
            QValue = QValueTemp
        # Return action with highest Q-value (greedy policy)
        return action
        #util.raiseNotDefined()

    # ε-greedy action selection: explore vs exploit
    def getAction(self, state):
        """
          Compute the action to take in the current state.  With
          probability self.epsilon, we should take a random action and
          take the best policy action otherwise.  Note that if there are
          no legal actions, which is the case at the terminal state, you
          should choose None as the action.

          HINT: You might want to use util.flipCoin(prob)
          HINT: To pick randomly from a list, use random.choice(list)
        """
        # Pick Action
        # Get all legal actions in current state
        legalActions = self.getLegalActions(state)
        # Initialize action as None (for terminal states)
        action = None
        "*** YOUR CODE HERE ***"
        # If no legal actions (terminal state), return None
        if not len(legalActions):
          return action
        # Flip coin with probability epsilon to decide explore vs exploit
        randomAction = util.flipCoin(self.epsilon)
        # Exploration: choose random action with probability epsilon
        if randomAction:
          action = random.choice(legalActions)
        # Exploitation: choose best action (greedy) with probability (1-epsilon)
        else:
          action = self.getPolicy(state)
        # Return chosen action (either random or greedy)
        return action

        util.raiseNotDefined()

    # Q-learning update rule: learn from experience
    def update(self, state, action, nextState, reward):
        """
          The parent class calls this to observe a
          state = action => nextState and reward transition.
          You should do your Q-Value update here

          NOTE: You should never call this function,
          it will be called on your behalf
        """
        "*** YOUR CODE HERE ***"
        #legalActions = self.getLegalActions(state)
        # Get current Q-value for the state-action pair
        curQValue = self.getQValue(state, action)
        #if not legalActions:
        #  self.QValues[(state, action)] = (1-self.alpha) * curQValue + self.alpha * reward
        #else:
        # Q-learning update rule:
        # Q(s,a) ← (1-α)Q(s,a) + α[r + γ max_a' Q(s',a')]
        # where:
        #   α = learning rate (self.alpha)
        #   γ = discount factor (self.discount)
        #   r = immediate reward
        #   max_a' Q(s',a') = value of next state (best Q-value from nextState)
        self.QValues[(state, action)] = (1-self.alpha) * curQValue + self.alpha * (reward \
                                          + self.discount * self.getValue(nextState) )
        #util.raiseNotDefined()

    # Get policy action (greedy action) for given state
    def getPolicy(self, state):
        return self.computeActionFromQValues(state)

    # Get value of state (maximum Q-value)
    def getValue(self, state):
        return self.computeValueFromQValues(state)


# Pacman-specific Q-Learning agent with tuned default parameters
class PacmanQAgent(QLearningAgent):
    "Exactly the same as QLearningAgent, but with different default parameters"

    # Constructor with Pacman-tuned hyperparameters
    def __init__(self, epsilon=0.05,gamma=0.8,alpha=0.2, numTraining=0, **args):
        """
        These default parameters can be changed from the pacman.py command line.
        For example, to change the exploration rate, try:
            python pacman.py -p PacmanQLearningAgent -a epsilon=0.1

        alpha    - learning rate
        epsilon  - exploration rate
        gamma    - discount factor
        numTraining - number of training episodes, i.e. no learning after these many episodes
        """
        # Set hyperparameters as command-line arguments
        args['epsilon'] = epsilon     # Low exploration (5%) for Pacman
        args['gamma'] = gamma         # Discount factor 0.8 (values near-term rewards)
        args['alpha'] = alpha         # Learning rate 0.2 (moderate updates)
        args['numTraining'] = numTraining  # Number of training episodes
        # Pacman is always agent index 0 in multi-agent games
        self.index = 0  # This is always Pacman
        # Call parent constructor with configured parameters
        QLearningAgent.__init__(self, **args)

    # Override getAction to inform parent class (for tracking/logging)
    def getAction(self, state):
        """
        Simply calls the getAction method of QLearningAgent and then
        informs parent of action for Pacman.  Do not change or remove this
        method.
        """
        # Get action using Q-learning policy (ε-greedy)
        action = QLearningAgent.getAction(self,state)
        # Inform parent class that action was taken (for bookkeeping)
        self.doAction(state,action)
        # Return the chosen action
        return action


# Approximate Q-Learning: uses function approximation to handle large state spaces
class ApproximateQAgent(PacmanQAgent):
    """
       ApproximateQLearningAgent

       You should only have to overwrite getQValue
       and update.  All other QLearningAgent functions
       should work as is.
    """
    # Constructor: initialize feature extractor and weight vector
    def __init__(self, extractor='IdentityExtractor', **args):
        # Look up and instantiate the feature extractor class by name
        # Feature extractor converts (state, action) → feature vector
        self.featExtractor = util.lookup(extractor, globals())()
        # Call parent constructor to initialize Q-learning parameters
        PacmanQAgent.__init__(self, **args)
        # Initialize weight vector as Counter (dictionary with default 0)
        # Instead of storing Q(s,a) for every state-action pair,
        # we learn weights w_i for features f_i(s,a)
        self.weights = util.Counter()

    # Getter for weight vector (for debugging/inspection)
    def getWeights(self):
        return self.weights

    # Compute Q-value using linear function approximation
    def getQValue(self, state, action):
        """
          Should return Q(state,action) = w * featureVector
          where * is the dotProduct operator
        """
        "*** YOUR CODE HERE ***"
        # Initialize Q-value as 0
        QValue = 0.0
        # Extract feature vector for this state-action pair
        # features is a Counter: {feature_name: feature_value}
        features = self.featExtractor.getFeatures(state, action)
        #print 'features', features
        # Compute Q-value as dot product: Q(s,a) = Σ w_i * f_i(s,a)
        for feature in features:
          #print feature
          # Add weighted feature value to Q-value
          QValue += features[feature] * self.weights[feature]
        # Return linear combination of features
        return QValue

        util.raiseNotDefined()

    # Update weight vector using gradient descent
    def update(self, state, action, nextState, reward):
        """
           Should update your weights based on transition
        """
        "*** YOUR CODE HERE ***"
        # Extract features for current state-action pair
        features = self.featExtractor.getFeatures(state, action)
        # Compute TD error (difference between target and prediction):
        # difference = [r + γ max_a' Q(s',a')] - Q(s,a)
        # This is the gradient direction for weight updates
        difference = reward + self.discount * self.getValue(nextState) - self.getQValue(state, action)
        # Update each weight using gradient descent:
        # w_i ← w_i + α * difference * f_i(s,a)
        # This is the approximate Q-learning update rule
        for feature in features:
          self.weights[feature] += self.alpha * difference * features[feature]

        #util.raiseNotDefined()

    # Called at end of each episode (game)
    def final(self, state):
        "Called at the end of each game."
        # call the super-class final method (handles episode counting, etc.)
        PacmanQAgent.final(self, state)

        # did we finish training?
        # After training episodes complete, learning stops (epsilon=0, alpha=0)
        if self.episodesSoFar == self.numTraining:
            # you might want to print your weights here for debugging
            "*** YOUR CODE HERE ***"
            #print 'self.weights',self.weights
            # Optionally print learned weights to see what features are important
            pass
