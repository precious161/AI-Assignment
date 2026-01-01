# Iterative Deeping A* Algorithm Implementation Code "Grid Path Finding"
#   Group Members                        ID
# 1. Feyruza Dawud                     UGR/7614/15
# 2. Hanan Mohammed                    UGR/0002/15
# 3. Hawi Yasin                        UGR/4877/15



# Grid definition
grid = [
    [0, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

start = (0, 0)
goal = (3, 3)

# Heuristic function
def heuristic(state, goal):
    return abs(state[0] - goal[0]) + abs(state[1] - goal[1])

# Get valid neighbors
def get_neighbors(state, grid):
    x, y = state
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
            if grid[nx][ny] == 0:
                neighbors.append((nx, ny))

    return neighbors

INF = float('inf')

# DFS with threshold
def dfs(path, g, threshold, grid, goal):
    current = path[-1]
    f = g + heuristic(current, goal)

    if f > threshold:
        return f

    if current == goal:
        return "FOUND"

    min_exceeded = INF

    for neighbor in get_neighbors(current, grid):
        if neighbor not in path:
            path.append(neighbor)
            result = dfs(path, g + 1, threshold, grid, goal)

            if result == "FOUND":
                return "FOUND"

            min_exceeded = min(min_exceeded, result)
            path.pop()

    return min_exceeded

# IDA* main function
def ida_star(start, goal, grid):
    threshold = heuristic(start, goal)
    path = [start]

    while True:
        result = dfs(path, 0, threshold, grid, goal)

        if result == "FOUND":
            return path

        if result == INF:
            return None

        threshold = result

# Run the algorithm
solution = ida_star(start, goal, grid)

if solution:
    print("Path found:")
    print(solution)
    print("Path length:", len(solution) - 1)
else:
    print("No path found")
