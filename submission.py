# Gabriele Sanfilippo SM3201618

# The project's repository, along with its
# development history, is available here:
# https://github.com/sanfix203/introai_project_taxi.git

# The solution proposed is based on A* search algorithm

from .environment import PASSENGER_WAITING, PASSENGER_IN_TAXI
from itertools import count
import heapq

class Agent():

  def __init__(self, env): #! Unchanged
    self.env = env # this is an instance of TaxiWorld
    self.plan = []
    self.search()

  def act(self): #! Unchanged
    """Core function called from the runner in order to take an action."""
    # It is assumed that self.search has been already called
    if self.plan:
      return self.plan.pop(0)
    return 0 # Fallback

  def heuristic(self, state):
    # The heuristic function is based on the Manhattan distance
    x, y, status, p_loc, d_loc = state

    px, py = self.env.stations[p_loc]["pos"]
    dx, dy = self.env.stations[d_loc]["pos"]

    if status == PASSENGER_WAITING:
        to_passenger = abs(x - px) + abs(y - py)
        to_destination = abs(px - dx) + abs(py - dy)
        return to_passenger + 1 + to_destination + 1

    if status == PASSENGER_IN_TAXI:
        return abs(x - dx) + abs(y - dy) + 1

    return abs(x - dx) + abs(y - dy)

  def search(self):
    # A* search
    env = self.env
    start = env.get_state()

    # Creating the priority queue for the frontier
    tie = count()
    frontier = [(self.heuristic(start), next(tie), 0, start)]
    best_g = {start: 0}
    parent = {start: None}
    closed = set() 

    while frontier:
      f, _, g, state = heapq.heappop(frontier)

      if state in closed:
          continue
      closed.add(state)

      # Check if the current state is the goal state
      if env.is_goal(state):
        actions = []
        while parent[state] is not None:
          state, action = parent[state]
          actions.append(action)
        actions.reverse()
        self.plan = actions
        return

      # Expand the current state by exploring its possible actions
      for action in env.get_possible_actions(state):
        nxt = env.get_successor(state, action)
        if nxt in closed:
          continue

        new_g = g + env.get_action_cost(state, action)

        # if the new g value is better than the best g value for the next state, update it and add to the frontier
        if new_g < best_g.get(nxt, float("inf")):
          best_g[nxt] = new_g
          parent[nxt] = (state, action)
          heapq.heappush(
            frontier,
            (new_g + self.heuristic(nxt), next(tie), new_g, nxt),
          )

    # In case no plan was found)
    self.plan = []
