from collections import deque
import heapq

# Initialize the Wumpus World grid
wumpusWorld = [
    ['', '', '', ''],
    ['', '', '', ''],
    ['', '', '', ''],
    ['', '', '', '']
]

# Place elements in the Wumpus World
wumpusWorld[3][1] = 'wumpus'  # Wumpus at position (3, 1)
wumpusWorld[2][2] = 'gold'    # Gold at position (2, 2)
wumpusWorld[0][0] = 'agent'   # Agent's starting position (0, 0)
wumpusWorld[0][2] = 'pit'     # Pit at position (0, 2)
wumpusWorld[2][0] = 'pit'     # Pit at position (2, 0)
wumpusWorld[2][1] = 'pit'     # Pit at position (2, 1)

# Possible actions the agent can take
actions = ['forward', 'backward', 'right', 'left']

# Print the initial state of the Wumpus World
print("Initial Wumpus World:")
for row in wumpusWorld:
    print(row)

# Initialize agent's starting position
start_x, start_y = 0, 0

def checkMoveValidity(x, y, move):
    """
    Check if a move is valid within the Wumpus World boundaries.
    
    Args:
    x (int): Current x-coordinate of the agent.
    y (int): Current y-coordinate of the agent.
    move (str): Move to be applied ('forward', 'backward', 'right', 'left').

    Returns:
    bool: True if the move is valid, False otherwise.
    """
    if move == 'forward' and x + 1 >= len(wumpusWorld):
        return False
    if move == 'backward' and x - 1 < 0:
        return False
    if move == 'right' and y + 1 >= len(wumpusWorld[0]):
        return False
    if move == 'left' and y - 1 < 0:
        return False
    return True

def applyMove(x, y, move):
    """
    Apply a move to get the new position of the agent.
    
    Args:
    x (int): Current x-coordinate of the agent.
    y (int): Current y-coordinate of the agent.
    move (str): Move to be applied ('forward', 'backward', 'right', 'left').

    Returns:
    tuple: New (x, y) coordinates after applying the move.
    """
    if move == 'forward':
        return x + 1, y
    elif move == 'backward':
        return x - 1, y
    elif move == 'right':
        return x, y + 1
    elif move == 'left':
        return x, y - 1

def heuristic(x, y, goal_x, goal_y):
    """
    Heuristic function to estimate the cost to reach the goal.
    Uses Manhattan distance.

    Args:
    x (int): Current x-coordinate.
    y (int): Current y-coordinate.
    goal_x (int): Goal's x-coordinate.
    goal_y (int): Goal's y-coordinate.

    Returns:
    int: Heuristic cost (Manhattan distance) to reach the goal.
    Manhattan distance formula: d = |x - x2| + |y - y2|.
    """
    return abs(x - goal_x) + abs(y - goal_y)

def greedyBfs(start_x, start_y):
    """
    Perform Greedy Best-First Search to find the path to the gold.
    
    Args:
    start_x (int): Starting x-coordinate of the agent.
    start_y (int): Starting y-coordinate of the agent.

    Returns:
    tuple: Path to the goal as a list of moves and the total cost.
    """
    # Find the goal coordinates
    # Initialize goal coordinates to None
    goal_x, goal_y = None, None
    # Search for the coordinates of the gold in the Wumpus World
    for i in range(len(wumpusWorld)):
        for j in range(len(wumpusWorld[0])):
            if wumpusWorld[i][j] == 'gold':
                 # Set goal coordinates when gold is found
                goal_x, goal_y = i, j
                break
        if goal_x is not None:
            break
    
    # Priority queue for Greedy BFS (min-heap)
    priority_queue = []
    heapq.heappush(priority_queue, (0, start_x, start_y, []))
    
    # Set to keep track of visited positions to avoid revisiting
    visited = set()
    
    # Add the starting position to the visited set
    visited.add((start_x, start_y))

    # While there are positions to explore in the priority queue
    while priority_queue:
        # Dequeue the position with the smallest heuristic cost
        _, x, y, path = heapq.heappop(priority_queue)

        # Check if the current position contains gold
        if wumpusWorld[x][y] == 'gold':
            # If yes, return the path taken to reach here and the total cost
            return path, len(path)
        
        # Iterate over all possible actions
        for move in actions:
            # Check if the move is valid (within the grid boundaries)
            if checkMoveValidity(x, y, move):
                # Apply the move to get the new position
                new_x, new_y = applyMove(x, y, move)
                
                # Check if the new position has not been visited
                if (new_x, new_y) not in visited:
                    # Skip hazardous cells (wumpus or pit)
                    if wumpusWorld[new_x][new_y] in ['wumpus', 'pit']:
                        continue

                    # Compute the heuristic cost
                    h_cost = heuristic(new_x, new_y, goal_x, goal_y)

                    # Enqueue the new position with its heuristic cost and updated path
                    heapq.heappush(priority_queue, (h_cost, new_x, new_y, path + [move]))

                    # Mark the new position as visited
                    visited.add((new_x, new_y))

    # If no path to the goal is found, return None and an infinite cost
    return None, float('inf')

def playGame():
    """
    Play the game by finding the path to the gold using Greedy BFS.
    Prints the path and the total cost if a path is found.
    """
    """
    Call the greedyBfs function to find the path and cost from the start position
    returns: path - A list of moves(e.g.,forward , right) representing the sequence of actions to reach the gold.
             cost - An integer representing the total number of moves in the path.
    """
    path, cost = greedyBfs(start_x, start_y)
    
    # Check if a path to the goal was found
    if path is None:
        # If no path is found, print a message and exit the function
        print("No path to the goal found!")
        return

    # If a path is found, print the path
    print("Path to the goal:")
    for step in path:
        print(step)
    
    # Print the total cost of the path
    print("Total cost:", cost)

# Start the game
playGame()
