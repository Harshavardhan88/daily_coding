# aho-corasick - find many patterns in a text in one pass
# builds a trie of the patterns, then failure links so the
# scan never has to backtrack when a partial match breaks
from collections import deque


def build(patterns):
    # each node: children, fail link, patterns ending here
    children = [{}]
    fail = [0]
    output = [[]]

    for word in patterns:
        node = 0
        for ch in word:
            if ch not in children[node]:
                children[node][ch] = len(children)
                children.append({})
                fail.append(0)
                output.append([])
            node = children[node][ch]
        output[node].append(word)

    # failure links, breadth first so shorter links are ready first
    queue = deque()
    for ch, node in children[0].items():
        fail[node] = 0
        queue.append(node)

    while queue:
        node = queue.popleft()
        for ch, child in children[node].items():
            # walk fail links until a node can take this character
            link = fail[node]
            while link != 0 and ch not in children[link]:
                link = fail[link]
            fail[child] = children[link].get(ch, 0)
            # patterns that are suffixes of this one also match here
            output[child] = output[child] + output[fail[child]]
            queue.append(child)

    return children, fail, output


def find_all(text, patterns):
    children, fail, output = build(patterns)
    matches = []
    node = 0

    for i, ch in enumerate(text):
        while node != 0 and ch not in children[node]:
            node = fail[node]
        node = children[node].get(ch, 0)
        for word in output[node]:
            # i is where the match ends, so work back to the start
            matches.append((word, i - len(word) + 1))

    return matches


def count_matches(text, patterns):
    return len(find_all(text, patterns))


# classic example: "he", "she" and "hers" all hide inside "ushers"
print(find_all("ushers", ["he", "she", "his", "hers"]))

print(find_all("aaaa", ["a", "aa", "aaa"]))
print(count_matches("aaaa", ["a", "aa", "aaa"]))

print(find_all("the cat sat on the mat", ["cat", "mat", "dog"]))
print(find_all("nothing here", ["xyz"]))
print(find_all("", ["a"]))
