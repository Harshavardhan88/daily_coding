# suffix array - starting positions of all suffixes, sorted
# lets us binary search for a pattern inside a long text


def build_suffix_array(text):
    n = len(text)
    if n == 0:
        return []

    # rank[i] = order of the suffix starting at i, for the part seen so far
    rank = [ord(ch) for ch in text]
    suffixes = list(range(n))
    step = 1

    while True:
        # sort by first half, then by the half starting step chars later
        suffixes.sort(key=lambda i: (rank[i], rank[i + step] if i + step < n else -1))

        new_rank = [0] * n
        for i in range(1, n):
            prev, curr = suffixes[i - 1], suffixes[i]
            prev_key = (rank[prev], rank[prev + step] if prev + step < n else -1)
            curr_key = (rank[curr], rank[curr + step] if curr + step < n else -1)
            new_rank[curr] = new_rank[prev] + (1 if curr_key > prev_key else 0)

        rank = new_rank
        if rank[suffixes[-1]] == n - 1:
            break  # every suffix has its own rank, so order is final
        step *= 2

    return suffixes


def find_pattern(text, pattern):
    # binary search over the sorted suffixes
    if not pattern or not text:
        return []

    suffixes = build_suffix_array(text)
    lo, hi = 0, len(suffixes)

    # first suffix that could start with pattern
    while lo < hi:
        mid = (lo + hi) // 2
        if text[suffixes[mid]:suffixes[mid] + len(pattern)] < pattern:
            lo = mid + 1
        else:
            hi = mid
    start = lo

    # first suffix past all the matches
    lo, hi = start, len(suffixes)
    while lo < hi:
        mid = (lo + hi) // 2
        if text[suffixes[mid]:suffixes[mid] + len(pattern)] <= pattern:
            lo = mid + 1
        else:
            hi = mid

    return sorted(suffixes[start:lo])


def longest_repeated(text):
    # longest substring that appears at least twice
    # neighbours in the suffix array share the longest prefixes
    if len(text) < 2:
        return ""

    suffixes = build_suffix_array(text)
    best = ""

    for i in range(1, len(suffixes)):
        a, b = suffixes[i - 1], suffixes[i]
        common = 0
        while a + common < len(text) and b + common < len(text) \
                and text[a + common] == text[b + common]:
            common += 1
        if common > len(best):
            best = text[a:a + common]

    return best


text = "banana"
print(build_suffix_array(text))  # [5, 3, 1, 0, 4, 2]
for i in build_suffix_array(text):
    print(i, text[i:])

print(find_pattern("banana", "ana"))       # [1, 3]
print(find_pattern("mississippi", "ssi"))  # [2, 5]
print(find_pattern("banana", "xyz"))       # []
print(longest_repeated("banana"))         # ana
print(longest_repeated("abcd"))           # (empty, nothing repeats)
print(build_suffix_array(""))              # []
print(build_suffix_array("a"))             # [0]
