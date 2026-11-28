# Gabriele Sanfilippo SM3201618

# this is a debugging file to experiment with
# the state rapresentation and the search algorithm

from .environment import TaxiWorld, RenderMode
from .submission import Agent


env = TaxiWorld(render_mode=RenderMode.RGB_ARRAY)

state = env.get_state()
print("state:", state)
print("legal actions:", env.get_possible_actions(state))

agent = Agent(env)
print("h(start) =", agent.heuristic(state))
print("plan:", agent.plan)

cost = 0
s = state
for a in agent.plan:
    cost += env.get_action_cost(s, a)
    s = env.get_successor(s, a)
print("plan cost =", cost, "steps =", len(agent.plan))

print("admissible at start:", agent.heuristic(state) <= cost)
