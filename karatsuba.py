# karatsuba multiplication - multiply big numbers faster than school method
# split each number in half, do 3 multiplications instead of 4


def karatsuba(x, y):
    # handle signs separately, work with positive numbers
    if x < 0 or y < 0:
        sign = -1 if (x < 0) != (y < 0) else 1
        return sign * karatsuba(abs(x), abs(y))

    # small numbers, just multiply directly
    if x < 10 or y < 10:
        return x * y

    # number of digits in the bigger one
    n = max(len(str(x)), len(str(y)))
    half = n // 2

    # split into high and low parts
    # x = a * 10^half + b, y = c * 10^half + d
    power = 10 ** half
    a, b = divmod(x, power)
    c, d = divmod(y, power)

    # the trick: (a + b) * (c + d) gives us the middle term
    # so we only need 3 multiplications
    ac = karatsuba(a, c)
    bd = karatsuba(b, d)
    middle = karatsuba(a + b, c + d) - ac - bd

    return ac * power * power + middle * power + bd


print(karatsuba(12, 34))          # 408
print(karatsuba(1234, 5678))      # 7006652
print(karatsuba(99999, 88888))    # 8888711112
print(karatsuba(0, 12345))        # 0
print(karatsuba(-123, 456))       # -56088
print(karatsuba(123456789, 987654321))  # 121932631112635269
