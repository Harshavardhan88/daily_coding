# manacher's algorithm - longest palindromic substring in linear time
# the trick is reusing what we already know about a mirror position
# instead of expanding around every centre from scratch


def longest_palindrome(s):
    if not s:
        return ""

    # put # between letters so even and odd palindromes look the same
    # "abba" becomes "#a#b#b#a#", centre of the palindrome is a #
    t = "#" + "#".join(s) + "#"
    radius = [0] * len(t)
    centre = 0
    right = 0  # right edge of the furthest palindrome found so far

    best_centre = 0
    best_radius = 0

    for i in range(len(t)):
        if i < right:
            mirror = 2 * centre - i
            radius[i] = min(right - i, radius[mirror])

        # try to grow the palindrome around i a bit more
        while (i - radius[i] - 1 >= 0 and i + radius[i] + 1 < len(t)
               and t[i - radius[i] - 1] == t[i + radius[i] + 1]):
            radius[i] += 1

        if i + radius[i] > right:
            centre = i
            right = i + radius[i]

        if radius[i] > best_radius:
            best_radius = radius[i]
            best_centre = i

    # map the centre and radius back to the original string
    start = (best_centre - best_radius) // 2
    return s[start:start + best_radius]


print(longest_palindrome("babad"))     # bab (or aba, same length)
print(longest_palindrome("cbbd"))      # bb
print(longest_palindrome("racecar"))   # racecar
print(longest_palindrome("forgeeksskeegfor"))  # geeksskeeg
print(longest_palindrome("a"))         # a
print(repr(longest_palindrome("")))    # ''
print(longest_palindrome("abcd"))      # a (no palindrome longer than 1)
