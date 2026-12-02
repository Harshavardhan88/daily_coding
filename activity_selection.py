# activity selection problem
# given a list of activities with start and finish times,
# pick the most activities you can do without any two overlapping.
# greedy trick: always take the activity that finishes first.

def max_activities(activities):
    # activities is a list of (name, start, finish) tuples
    # sort by finish time so the earliest finisher comes first
    ordered = sorted(activities, key=lambda a: a[2])

    picked = []
    last_finish = -1
    for name, start, finish in ordered:
        if start >= last_finish:
            picked.append((name, start, finish))
            last_finish = finish

    return picked


def count_activities(activities):
    return len(max_activities(activities))


# example 1: classic set of activities
talks = [
    ("a", 1, 4),
    ("b", 3, 5),
    ("c", 0, 6),
    ("d", 5, 7),
    ("e", 3, 9),
    ("f", 5, 9),
    ("g", 6, 10),
    ("h", 8, 11),
    ("i", 8, 12),
    ("j", 2, 14),
    ("k", 12, 16),
]

print(max_activities(talks))
print("count:", count_activities(talks))

# example 2: activities that all fit
morning = [("gym", 6, 7), ("breakfast", 7, 8), ("class", 8, 10), ("lunch", 12, 13)]
print(max_activities(morning))

# example 3: everything overlaps, only one fits
clash = [("x", 1, 5), ("y", 2, 6), ("z", 3, 7)]
print(max_activities(clash))
print("count:", count_activities(clash))

# example 4: empty list
print(max_activities([]))
