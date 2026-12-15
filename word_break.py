# word break - can a string be split into words from a dictionary?
# dp[i] means the first i characters can be split properly

def can_break(s, words):
    word_set = set(words)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True  # empty string is fine

    for i in range(1, n + 1):
        for j in range(i):
            # s[:j] works and s[j:i] is a word, so s[:i] works too
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


def break_words(s, words):
    # same idea, but also remember where each split came from
    word_set = set(words)
    n = len(s)
    dp = [False] * (n + 1)
    prev = [-1] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                prev[i] = j
                break

    if not dp[n]:
        return None

    # walk back from the end to collect the words
    result = []
    i = n
    while i > 0:
        j = prev[i]
        result.append(s[j:i])
        i = j
    result.reverse()
    return result


print(can_break("leetcode", ["leet", "code"]))
print(break_words("leetcode", ["leet", "code"]))

print(can_break("applepenapple", ["apple", "pen"]))
print(break_words("applepenapple", ["apple", "pen"]))

print(can_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))
print(break_words("catsandog", ["cats", "dog", "sand", "and", "cat"]))

print(can_break("", ["a"]))
print(can_break("a", ["b"]))
print(break_words("aaaaaaa", ["aaaa", "aaa"]))
