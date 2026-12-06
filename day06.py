from collections import defaultdict
from tqdm import tqdm
data = open('data06.txt')

lights = defaultdict(lambda: set())
for line in data:
    src, goals = line.split("-")
    if "\n" in goals:
        goals = goals[:-1]
    for goal in goals.split(","):
        lights[src].add(goal)
        lights[goal].add(src)

def bfs(start, goal):
    costs = defaultdict(lambda: -1)
    queue = [(start, 0)]
    while queue:
        node, cost = queue.pop(0)
        for neigh in lights[node]:
            if costs[neigh] == -1:
                costs[neigh] = cost+1
                queue.append((neigh, cost+1))
    return costs

corners = [x for x in lights if len(lights[x])==2]
node_costs = defaultdict(lambda: set())
for i, c1 in tqdm(enumerate(corners)):
    for c2 in corners[i+1:]:
        if c1 == c2:
            continue
        cost = bfs(c1, c2)
        for key in cost.keys():
            node_costs[key].add(cost[key])
for key in node_costs.keys():
    if len(node_costs[key]) == 1:
        print(key)


# Part 2

from collections import defaultdict
from tqdm import tqdm
data = open('data06.txt')

coords = {"1": (47,30), "2":(29,59), "3":(56,35)}
goal_coord = "2026"

lights = defaultdict(lambda: set())
for line in data:
    src, goals = line.split("-")
    if "\n" in goals:
        goals = goals[:-1]
    for goal in goals.split(","):
        lights[src].add(goal)
        lights[goal].add(src)

def bfs(start, goal):
    costs = defaultdict(lambda: -1)
    queue = [(start, 0)]
    while queue:
        node, cost = queue.pop(0)
        for neigh in lights[node]:
            if costs[neigh] == -1 or costs[neigh] > cost+1:
                costs[neigh] = cost+1
                queue.append((neigh, cost+1))
                if neigh == goal:
                    return costs
    return costs

corners = [x for x in lights if len(lights[x])==2]
node_costs = []
for node1 in coords.keys():
    nodecost = bfs(node1, goal_coord)
    node_costs.append((node1, nodecost[goal_coord]))

common_spots = set()
for node, cost in node_costs:
    nodeset = set()
    for x in range(-cost, cost+1):
        for y in range(-cost, cost+1):
            if abs(x)+abs(y)!=cost:
                continue
            xc, yc = coords[node]
            nodeset.add((xc+x, yc+y))
    if len(common_spots) != 0:
        common_spots = common_spots.intersection(nodeset)
    else:
        common_spots = nodeset

print("Candidates", common_spots)