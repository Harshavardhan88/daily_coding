# convex hull - the smallest shape that covers all the points,
# like stretching a rubber band around nails on a board.
# using andrew's monotone chain: sort the points, then build
# the lower half and the upper half one point at a time.

def cross(o, a, b):
    # positive means o -> a -> b turns left,
    # zero means the three points are on one line
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    points = sorted(set(points))  # remove duplicates, sort by x then y
    if len(points) <= 1:
        return points

    lower = []
    for p in points:
        # pop while the last turn is not a left turn,
        # those points would end up inside the hull
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # join both halves, dropping the last point of each
    # because it is repeated as the first of the other half
    return lower[:-1] + upper[:-1]


points = [(0, 0), (1, 1), (2, 2), (4, 4), (0, 4), (4, 0), (2, 1)]
print(convex_hull(points))  # [(0, 0), (4, 0), (4, 4), (0, 4)]

# points on the edge are dropped, only the corners stay
print(convex_hull([(0, 0), (2, 0), (4, 0), (4, 3), (0, 3)]))

# all points on one line -> just the two ends
print(convex_hull([(0, 0), (1, 1), (2, 2), (3, 3)]))

print(convex_hull([(5, 5)]))       # single point
print(convex_hull([(0, 0), (3, 4)]))  # two points
print(convex_hull([]))             # empty
