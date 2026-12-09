# a* search - shortest path on a grid, guided by a guess of
# how far the goal still is, so it checks fewer cells than bfs
import heapq


def guess(cell, goal):
    # manhattan distance, fine when moving up/down/left/right
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def a_star(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])
    # heap items are (estimated total, cost so far, cell)
    heap = [(guess(start, goal), 0, start)]
    came_from = {start: None}
    cost = {start: 0}

    while heap:
        _, so_far, cell = heapq.heappop(heap)
        if cell == goal:
            break
        if so_far > cost.get(cell, 10 ** 9):
            continue  # old heap entry, a cheaper way was already found
        r, c = cell
        for nr, nc in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == "#":
                continue  # wall
            nxt = (nr, nc)
            new_cost = so_far + 1
            if new_cost < cost.get(nxt, 10 ** 9):
                cost[nxt] = new_cost
                came_from[nxt] = cell
                heapq.heappush(heap, (new_cost + guess(nxt, goal), new_cost, nxt))

    if goal not in came_from:
        return None  # no way through

    # walk back from the goal to get the path
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return path


def show(grid, path):
    marked = [list(row) for row in grid]
    for r, c in path:
        if marked[r][c] == ".":
            marked[r][c] = "*"
    for row in marked:
        print("".join(row))


grid = [
    "S....",
    ".###.",
    ".#...",
    ".#...",
    "....G",
]
path = a_star(grid, (0, 0), (4, 4))
print(path)
print("steps:", len(path) - 1)
show(grid, path)

# goal walled off completely
blocked = [
    "S#G",
    "###",
    "...",
]
print(a_star(blocked, (0, 0), (0, 2)))

# open grid, straight shot along the top row
open_grid = ["S..G", "...."]
print(a_star(open_grid, (0, 0), (0, 3)))
