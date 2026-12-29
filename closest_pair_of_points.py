# closest pair of points - divide and conquer
# split the points by x, solve each half, then only check
# points near the middle line for a closer pair across halves
import math


def distance(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def brute_force(points):
    best = None
    best_dist = float("inf")
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = distance(points[i], points[j])
            if d < best_dist:
                best_dist = d
                best = (points[i], points[j])
    return best, best_dist


def solve(points_by_x):
    n = len(points_by_x)
    if n <= 3:
        return brute_force(points_by_x)

    mid = n // 2
    mid_x = points_by_x[mid][0]
    left_pair, left_dist = solve(points_by_x[:mid])
    right_pair, right_dist = solve(points_by_x[mid:])

    if left_dist <= right_dist:
        best, best_dist = left_pair, left_dist
    else:
        best, best_dist = right_pair, right_dist

    # only points within best_dist of the middle line can beat it
    strip = [p for p in points_by_x if abs(p[0] - mid_x) < best_dist]
    strip.sort(key=lambda p: p[1])

    for i in range(len(strip)):
        # in practice only a few next points can be close enough
        for j in range(i + 1, len(strip)):
            if strip[j][1] - strip[i][1] >= best_dist:
                break
            d = distance(strip[i], strip[j])
            if d < best_dist:
                best_dist = d
                best = (strip[i], strip[j])

    return best, best_dist


def closest_pair(points):
    if len(points) < 2:
        return None, float("inf")
    points_by_x = sorted(points)
    return solve(points_by_x)


points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
pair, dist = closest_pair(points)
print(pair, round(dist, 4))  # (2, 3) and (3, 4), distance 1.4142

pair, dist = closest_pair([(0, 0), (10, 10), (10, 0), (0, 10)])
print(pair, dist)  # any side of the square, distance 10

pair, dist = closest_pair([(1, 1), (1, 1), (5, 5)])
print(pair, dist)  # same point twice, distance 0

print(closest_pair([(7, 7)]))  # only one point
print(closest_pair([]))
