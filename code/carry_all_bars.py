"""Reduced carry persistence over Z by digit sums, without boundary matrices."""

import argparse
from collections import Counter

from carry_persistence import bar_order, barcode, digit_sum


def interval(base, highest, total, digit_total, size):
    """Return the unique bar of this non-power subset, or None."""
    if total % base != base - 1:
        return None
    birth = (digit_total - digit_sum(total, base)) // (base - 1)
    shift = 0
    place = 1
    while place < highest:
        place *= base
        digit = total // place % base
        if digit < base - 2:
            return None
        if digit == base - 2:
            shift += 1
    length = 1
    above = total // (highest * base)
    while above % base == base - 1:
        length += 1
        above //= base
    return size + shift - 1, birth + shift, birth + shift + length


def all_bars(base, n):
    if base < 2 or n < 1:
        raise ValueError("requires base >= 2 and n >= 1")
    states = Counter({(0, 0, 0): 1})
    next_power = 1
    for vertex in range(1, n + 1):
        if vertex == next_power:
            next_power *= base
            continue
        digits = digit_sum(vertex, base)
        # Reverse total order prevents using the same vertex twice.
        for total, digit_total, size in sorted(states, reverse=True):
            states[total + vertex, digit_total + digits, size + 1] += states[total, digit_total, size]
    result = Counter()
    for state, count in states.items():
        bar = interval(base, next_power // base, *state)
        if bar is not None:
            result[bar] += count
    return result


def binary_summary(n):
    """Number of reduced bars and maximum length, from n alone."""
    if n < 3:
        return 0, 0
    highest = 1 << (n.bit_length() - 1)
    total = n * (n + 1) // 2 - (2 * highest - 1)
    odd_max = total if total % 2 else total - 3
    return 1 << (n - n.bit_length() - 1), (1 + odd_max // (2 * highest)).bit_length()


def verify():
    cases = 0
    for base in range(2, 9):
        for n in range(1, 15):
            full_birth = (sum(digit_sum(i, base) for i in range(1, n + 1))
                          - digit_sum(n * (n + 1) // 2, base)) // (base - 1)
            expected = barcode(base, n, full_birth)
            actual = all_bars(base, n)
            if actual != expected:
                raise AssertionError((base, n, actual - expected, expected - actual))
            if base == 2:
                summary = actual.total(), max((d-b for _, b, d in actual), default=0)
                if summary != binary_summary(n):
                    raise AssertionError((n, summary))
            cases += 1
    print(f"All {cases} full filtrations agree with F2 boundary reduction.")
    # Independent subset-sum recurrence, one bit for each attainable sum.
    reachable = 1
    for n in range(1, 257):
        if n & (n - 1):
            reachable |= reachable << n
        top = 1 << (n.bit_length() - 1)
        length = 0
        for start in range(0, reachable.bit_length(), 2 * top):
            odd_mask = 2 * ((1 << (2 * top)) - 1) // 3
            if (reachable >> start) & odd_mask:
                block = start // (2 * top) + 1
                length = max(length, (block & -block).bit_length())
        if length != binary_summary(n)[1]:
            raise AssertionError((n, length))
    print("Binary maximum lengths agree with subset sums for n = 1..256.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=int, nargs="?")
    parser.add_argument("n", type=int, nargs="?")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        verify()
    elif args.base is None or args.n is None or args.base < 2 or args.n < 1:
        parser.error("supply base >= 2 and n >= 1, or --verify")
    else:
        bars = all_bars(args.base, args.n)
        for (degree, birth, death), count in sorted(bars.items(), key=bar_order):
            print(f"H{degree} [{birth},{death}) x {count}")
        print(f"Total: {bars.total()}, longest: {max((d-b for _, b, d in bars), default=0)}")
