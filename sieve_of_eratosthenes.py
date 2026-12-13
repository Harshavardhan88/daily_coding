# sieve of eratosthenes - find all primes up to n
# start by assuming every number is prime, then cross out
# the multiples of each prime we find

def primes_upto(n):
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            # cross out multiples of p, starting from p*p
            # smaller multiples were already crossed out
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
        p += 1

    primes = []
    for num in range(2, n + 1):
        if is_prime[num]:
            primes.append(num)
    return primes


def count_primes(n):
    return len(primes_upto(n))


print(primes_upto(30))
print(primes_upto(10))
print(primes_upto(2))
print(primes_upto(1))
print("primes up to 100:", count_primes(100))
print("primes up to 1000:", count_primes(1000))
