# z algorithm - for each position, how long the substring
# starting there matches the prefix of the whole string


def z_array(s):
    n = len(s)
    z = [0] * n
    left = 0
    right = 0

    for i in range(1, n):
        if i <= right:
            # reuse what we already know from inside the window
            z[i] = min(right - i + 1, z[i - left])

        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1

        if i + z[i] - 1 > right:
            left = i
            right = i + z[i] - 1

    return z


def find_pattern(text, pattern):
    if not pattern or not text:
        return []

    # join with a character that is not in either string
    combined = pattern + "$" + text
    z = z_array(combined)

    places = []
    for i in range(len(pattern) + 1, len(combined)):
        if z[i] == len(pattern):
            places.append(i - len(pattern) - 1)

    return places


def count_pattern(text, pattern):
    return len(find_pattern(text, pattern))


print(z_array("aaaaa"))          # [0, 4, 3, 2, 1]
print(z_array("aabcaabxaaaz"))  # [0, 1, 0, 0, 3, 1, 0, 0, 2, 2, 1, 0]

print(find_pattern("ababcabcabababd", "ababd"))  # [10]
print(find_pattern("aaaaa", "aa"))                # [0, 1, 2, 3]
print(find_pattern("hello world", "xyz"))         # []
print(count_pattern("abababab", "ab"))            # 4
print(find_pattern("", "a"))                      # []
print(find_pattern("abc", ""))                    # []
