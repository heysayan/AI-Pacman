# search.py
# ---------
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


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

# Import the util module which contains data structures like Stack, Queue, and PriorityQueue
import util
# Import heapq module for heap queue algorithm (priority queue implementation)
import heapq

# Define the SearchProblem class as an abstract base class for search problems
class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    # Method to get the starting state of the search problem
    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        # Raise an exception if this method is not implemented in subclass
        util.raiseNotDefined()

    # Method to check if a given state is the goal state
    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        # Raise an exception if this method is not implemented in subclass
        util.raiseNotDefined()

    # Method to get all possible successor states from current state
    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        # Raise an exception if this method is not implemented in subclass
        util.raiseNotDefined()

    # Method to calculate the total cost of a sequence of actions
    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        # Raise an exception if this method is not implemented in subclass
        util.raiseNotDefined()


# Function that returns a hardcoded solution for the tiny maze
def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    # Import the Directions class from the game module
    from game import Directions
    # Create a shorthand variable for the SOUTH direction
    s = Directions.SOUTH
    # Create a shorthand variable for the WEST direction
    w = Directions.WEST
    # Return a hardcoded list of moves that solves the tiny maze
    return  [s, s, w, s, w, w, s, w]

# Depth-First Search algorithm implementation
def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:
    """
    #print "Start:", problem.getStartState()
    #print "Is the start a goal?", problem.isGoalState(problem.getStartState())
    #print "Start's successors:", problem.getSuccessors(problem.getStartState())
    #print type(problem.getSuccessors(problem.getStartState())[0])
    #print "(1,1) is Goal?:", problem.isGoalState((1,1))
    #print "End Successors:", problem.getSuccessors((1,1))
    #print '\n'
    "*** YOUR CODE HERE ***"
    # command:
    #   python pacman.py -l tinyMaze -p SearchAgent --frameTime 0
    #   python pacman.py -l mediumMaze -p SearchAgent --frameTime 0
    #   python pacman.py -l bigMaze -z .5 -p SearchAgent --frameTime 0

    # Initialize a Stack data structure for the frontier (LIFO - Last In First Out)
    # This ensures DFS behavior: most recently added nodes are explored first
    Frontier = util.Stack()
    # Initialize an empty list to keep track of visited states to avoid cycles
    Visited = []
    # Push the initial state onto the frontier with an empty action list
    # The tuple contains (state, list_of_actions_to_reach_state)
    Frontier.push( (problem.getStartState(), []) )
    # Mark the starting state as visited
    Visited.append( problem.getStartState() )

    # Continue searching while the frontier is not empty
    while Frontier.isEmpty() == 0:
        # Pop the most recently added state from the frontier (LIFO behavior)
        state, actions = Frontier.pop()

        # Iterate through all successor states of the current state
        for next in problem.getSuccessors(state):
            # Extract the next state from the successor tuple
            n_state = next[0]
            # Extract the direction/action needed to reach next state
            n_direction = next[1]
            # Check if this state has not been visited yet
            if n_state not in Visited:
                # Check if this state is the goal state
                if problem.isGoalState(n_state):
                    #print 'Find Goal'
                    # If goal found, return the sequence of actions to reach it
                    return actions + [n_direction]
                else:
                    # If not goal, add this state to frontier for later exploration
                    # Include the updated action list to reach this state
                    Frontier.push( (n_state, actions + [n_direction]) )
                    # Mark this state as visited to avoid revisiting
                    Visited.append( n_state )

    # If no solution is found, raise an error
    util.raiseNotDefined()

# Breadth-First Search algorithm implementation
def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    #python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs --frameTime 0
    #python pacman.py -l bigMaze -p SearchAgent -a fn=bfs -z .5 --frameTime 0
    "*** YOUR CODE HERE ***"

    # Initialize a Queue data structure for the frontier (FIFO - First In First Out)
    # This ensures BFS behavior: oldest nodes are explored first (level by level)
    Frontier = util.Queue()
    # Initialize an empty list to keep track of visited states
    Visited = []
    # Enqueue the initial state onto the frontier with an empty action list
    # The tuple contains (state, list_of_actions_to_reach_state)
    Frontier.push( (problem.getStartState(), []) )
    #print 'Start',problem.getStartState()
    #Visited.append( problem.getStartState() )

    # Continue searching while the frontier is not empty
    while Frontier.isEmpty() == 0:
        # Dequeue the oldest state from the frontier (FIFO behavior)
        state, actions = Frontier.pop()

        # Iterate through all successor states of the current state
        for next in problem.getSuccessors(state):
            # Extract the next state from the successor tuple
            n_state = next[0]
            # Extract the direction/action needed to reach next state
            n_direction = next[1]
            # Check if this state has not been visited yet
            if n_state not in Visited:
                # Check if this state is the goal state
                if problem.isGoalState(n_state):
                    #print 'Find Goal'
                    # If goal found, return the sequence of actions to reach it
                    return actions + [n_direction]
                # Enqueue this state to frontier for later exploration
                # Include the updated action list to reach this state
                Frontier.push( (n_state, actions + [n_direction]) )
                # Mark this state as visited to avoid revisiting
                Visited.append( n_state )

    # If no solution is found, raise an error
    util.raiseNotDefined()

# Uniform Cost Search algorithm implementation
def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    #python pacman.py -l mediumMaze -p SearchAgent -a fn=ucs
    #python pacman.py -l mediumDottedMaze -p StayEastSearchAgent
    #python pacman.py -l mediumScaryMaze -p StayWestSearchAgent

    # Helper function to update or insert items in the priority queue
    def _update(Frontier, item, priority):
        # Iterate through all items in the heap to find if state already exists
        for index, (p, c, i) in enumerate(Frontier.heap):
            # Check if the state in the heap matches the new item's state
            if i[0] == item[0]:
                # If existing priority is better or equal, don't update
                if p <= priority:
                    break
                # If new priority is better, remove old entry
                del Frontier.heap[index]
                # Add the new entry with better priority
                Frontier.heap.append((priority, c, item))
                # Restore heap property after modification
                heapq.heapify(Frontier.heap)
                break
        else:
            # If state not found in frontier, add it as a new entry
            Frontier.push(item, priority)

    # Initialize a PriorityQueue for the frontier (min-heap based on cost)
    # Lower cost nodes are explored first
    Frontier = util.PriorityQueue()
    # Initialize an empty list to keep track of visited states
    Visited = []
    # Push the initial state onto the frontier with cost 0
    # The tuple contains (state, list_of_actions), priority is 0
    Frontier.push( (problem.getStartState(), []), 0 )
    # Mark the starting state as visited
    Visited.append( problem.getStartState() )

    # Continue searching while the frontier is not empty
    while Frontier.isEmpty() == 0:
        # Pop the state with lowest cost from the frontier
        state, actions = Frontier.pop()

        # Check if current state is the goal state
        if problem.isGoalState(state):
            # If goal found, return the sequence of actions
            return actions

        # Check if this state has not been visited yet
        if state not in Visited:
            # Mark this state as visited
            Visited.append( state )

        # Iterate through all successor states of the current state
        for next in problem.getSuccessors(state):
            # Extract the next state from the successor tuple
            n_state = next[0]
            # Extract the direction/action needed to reach next state
            n_direction = next[1]
            # Check if this state has not been visited yet
            if n_state not in Visited:
                # Update or add this state to frontier with its cumulative cost
                # Cost is calculated as the total cost of all actions to reach n_state
                _update( Frontier, (n_state, actions + [n_direction]), problem.getCostOfActions(actions+[n_direction]) )
    # If no solution is found, raise an error
    util.raiseNotDefined()

# A null heuristic function that always returns 0
def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    # Return 0 as this is a trivial heuristic (makes A* behave like UCS)
    return 0

# A* Search algorithm implementation
def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    # python pacman.py -l bigMaze -z .5 -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic --frameTime 0
    # print heuristic(problem.getStartState(), problem) 34

    # Helper function to update or insert items in the priority queue
    def _update(Frontier, item, priority):
        # Iterate through all items in the heap to find if state already exists
        for index, (p, c, i) in enumerate(Frontier.heap):
            # Check if the state in the heap matches the new item's state
            if i[0] == item[0]:
                # If existing priority (f-value) is better or equal, don't update
                if p <= priority:
                    break
                # If new priority is better, remove old entry
                del Frontier.heap[index]
                # Add the new entry with better priority
                Frontier.heap.append((priority, c, item))
                # Restore heap property after modification
                heapq.heapify(Frontier.heap)
                break
        else:
            # If state not found in frontier, add it as a new entry
            Frontier.push(item, priority)

    # Initialize a PriorityQueue for the frontier (min-heap based on f = g + h)
    # f is the estimated total cost through this node
    Frontier = util.PriorityQueue()
    # Initialize an empty list to keep track of visited states
    Visited = []
    # Push the initial state with priority = heuristic value (g=0 at start)
    # The tuple contains (state, list_of_actions), priority is h(start)
    Frontier.push( (problem.getStartState(), []), heuristic(problem.getStartState(), problem) )
    # Mark the starting state as visited
    Visited.append( problem.getStartState() )

    # Continue searching while the frontier is not empty
    while Frontier.isEmpty() == 0:
        # Pop the state with lowest f-value (g + h) from the frontier
        state, actions = Frontier.pop()
        #print state
        # Check if current state is the goal state
        if problem.isGoalState(state):
            #print 'Find Goal'
            # If goal found, return the sequence of actions
            return actions

        # Check if this state has not been visited yet
        if state not in Visited:
            # Mark this state as visited
            Visited.append( state )

        # Iterate through all successor states of the current state
        for next in problem.getSuccessors(state):
            # Extract the next state from the successor tuple
            n_state = next[0]
            # Extract the direction/action needed to reach next state
            n_direction = next[1]
            # Check if this state has not been visited yet
            if n_state not in Visited:
                # Update or add this state to frontier with f = g + h
                # g (cost so far) = problem.getCostOfActions(actions+[n_direction])
                # h (heuristic estimate) = heuristic(n_state, problem)
                # f (total estimated cost) = g + h
                _update( Frontier, (n_state, actions + [n_direction]), \
                    problem.getCostOfActions(actions+[n_direction])+heuristic(n_state, problem) )

    # If no solution is found, raise an error
    util.raiseNotDefined()


# Abbreviations section - provides shorter names for the search functions
# This allows using 'bfs' instead of typing 'breadthFirstSearch'
bfs = breadthFirstSearch
# This allows using 'dfs' instead of typing 'depthFirstSearch'
dfs = depthFirstSearch
# This allows using 'astar' instead of typing 'aStarSearch'
astar = aStarSearch
# This allows using 'ucs' instead of typing 'uniformCostSearch'
ucs = uniformCostSearch
