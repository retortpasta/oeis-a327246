"""Exact checks of the seed counterexample and the length-count recurrence."""
from collections import Counter


def digits(n):
    return len(str(n))


def stream(seed, steps):
    current = seed
    counts = Counter()
    for _ in range(steps):
        yield current
        length = digits(current)
        counts[length] += 1
        current = int(str(length)+str(counts[length]))


def totals(limit):
    c = {1: 1}
    for s in range(2, limit+1):
        c[s] = 81 * (s-1) * 10**(s-2)
        for j in range(1, s):
            start = 10**(s-digits(j)-1)
            allowed = max(0, min(9*start, c[j]-start+1))
            c[s] -= 9*start - allowed
    return c


def main():
    zero = list(stream(0, 26))
    hundred = list(stream(100, 26))
    assert zero[2:12] == hundred[2:12] == list(range(21, 30)) + [210]
    assert (zero[12], hundred[12]) == (31, 32)
    assert zero[2:] == list(stream(10, 25))[1:]
    assert zero[2:] == list(stream(21, 25))[1:]
    c = totals(100)
    assert (c[1], c[2], c[3]) == (1, 73, 1504)
    assert all(c[s] >= 10**(s-digits(s)) for s in range(2, 101))
    # For each short target length, sum over every possible predecessor.
    for s in range(2, 6):
        incoming = 0
        for j in range(1, 10**(s-1)):
            lo = 10**(s-digits(j)-1)
            available = c[j] if j in c else 9*10**s
            incoming += max(0, min(available, 10*lo-1)-lo+1)
        assert incoming == c[s]
    # Directly generate the first outputs of all lengths through 21.
    # Only visit indices with a concatenation of at most three digits matter.
    words = Counter(int(str(j)+str(k)) for j in range(1, 100)
                    for k in range(1, min(c[j], 10**(3-digits(j))-1)+1))
    assert min(w for w, count in words.items() if count > 1) == 211
    assert (words[210], words[211]) == (1, 2)
    print("A327246: seed check, incoming counts and short words passed.")
    print("Total visits to lengths 1..6:", list(c.values())[:6])


if __name__ == "__main__":
    main()
