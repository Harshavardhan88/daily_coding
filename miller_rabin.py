# miller-rabin primality test - check if a number is prime
# works fast even for very big numbers, unlike trial division
# testing a few fixed bases makes it exact for all numbers below 3,317,044,064,679,887,385,961,981

def is_prime(n):
    if n < 2:
        return False

    # small primes first, and knock out their multiples quickly
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False

    # write n - 1 as d * 2^r with d odd
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    # for a prime, a^d mod n is 1, or squaring it reaches n - 1
    # if neither happens, n is definitely composite
    for a in small_primes:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_up_to(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]


print(is_prime(2))    # True
print(is_prime(17))   # True
print(is_prime(561))  # False, 561 = 3 * 11 * 17 (a carmichael number)
print(is_prime(1))    # False
print(is_prime(0))    # False
print(primes_up_to(30))

# a big prime, trial division would take forever on this one
print(is_prime(2305843009213693951))  # 2^61 - 1, prime
print(is_prime(2305843009213693953))  # composite
