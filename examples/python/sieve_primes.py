def sieve_primes(a):
    flags = [True] * (a + 1)
    for p in range(2, a+1):
        if flags[p]:
            for j in range(p*p, a+1, p):
                flags[j] = False
    return [p for p in range(2, a+1) if flags[p]]


if __name__ == "__main__":
    assert sieve_primes(10) == [2, 3, 5, 7]
