# boyer-moore string search
# compare the pattern from right to left, and on a mismatch
# jump ahead using the bad character rule instead of moving by 1


def bad_char_table(pattern):
    # last position of each character in the pattern
    table = {}
    for i, ch in enumerate(pattern):
        table[ch] = i
    return table


def boyer_moore_search(text, pattern):
    # return a list of starting indexes where pattern occurs in text
    n = len(text)
    m = len(pattern)
    if m == 0 or m > n:
        return []

    table = bad_char_table(pattern)
    result = []
    shift = 0  # where the pattern currently sits over the text

    while shift <= n - m:
        j = m - 1
        # match from the right end backwards
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            result.append(shift)
            # move past this match, but keep overlapping ones possible
            if shift + m < n:
                last = table.get(text[shift + m], -1)
                shift += m - last
            else:
                shift += 1
        else:
            # line up the mismatched character with its last spot
            # in the pattern, never shift backwards
            last = table.get(text[shift + j], -1)
            shift += max(1, j - last)

    return result


def count_occurrences(text, pattern):
    return len(boyer_moore_search(text, pattern))


text = "ABAAABCDABCABCD"
print(boyer_moore_search(text, "ABC"))   # [4, 8, 11]
print(count_occurrences(text, "ABC"))    # 3

print(boyer_moore_search("aaaaa", "aa"))          # [0, 1, 2, 3] overlapping
print(boyer_moore_search("hello world", "world")) # [6]
print(boyer_moore_search("hello", "xyz"))         # []
print(boyer_moore_search("hi", "hello"))          # pattern longer than text
print(boyer_moore_search("abc", ""))              # []
