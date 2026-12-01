"""Compute reduced carry persistence over F_2 using the Python standard library."""

import argparse
from collections import Counter
from functools import cache
from math import comb


def digit_sum(value, base):
    total = 0
    while value:
        value, digit = divmod(value, base)
        total += digit
    return total


def filtered_faces(base, n, limit):
    """Return (birth, size, vertex mask) for each nonempty face up to limit."""
    digit_sums = [digit_sum(value, base) for value in range(n * (n + 1) // 2 + 1)]
    faces = []

    def extend(first, total, digit_total, size, mask):
        for value in range(first, n + 1):
            new_total = total + value
            new_digit_total = digit_total + digit_sums[value]
            birth = (new_digit_total - digit_sums[new_total]) // (base - 1)
            if birth > limit:
                continue
            new_mask = mask | (1 << (value - 1))
            faces.append((birth, size + 1, new_mask))
            extend(value + 1, new_total, new_digit_total, size + 1, new_mask)

    extend(1, 0, 0, 0, 0)
    faces.sort()
    return faces


def barcode(base, n, limit):
    """Count (degree, birth, death); None means alive through limit."""
    faces = filtered_faces(base, n, limit)
    index = {mask: row for row, (_, _, mask) in enumerate(faces)}
    pivot_columns = {}
    surviving_births = set()
    bars = Counter()
    for column, (birth, size, mask) in enumerate(faces):
        boundary = set()
        if size > 1:
            bits = mask
            while bits:
                vertex = bits & -bits
                boundary.add(index[mask ^ vertex])
                bits ^= vertex

        while boundary:
            pivot = max(boundary)
            previous = pivot_columns.get(pivot)
            if previous is not None:
                boundary.symmetric_difference_update(previous)
                continue
            pivot_columns[pivot] = boundary
            surviving_births.remove(pivot)
            earlier_birth = faces[pivot][0]
            if earlier_birth < birth:
                bars[size - 2, earlier_birth, birth] += 1
            break
        else:
            surviving_births.add(column)

    for column in surviving_births:
        birth, size, _ = faces[column]
        bars[size - 1, birth, None] += 1
    bars[0, 0, None] -= 1  # Discard the single essential ordinary H_0 bar.
    return +bars


@cache
def nonsingleton_partitions(elements, blocks):
    if blocks == 0:
        return int(elements == 0)
    if elements < 2 * blocks:
        return 0
    return sum(
        comb(elements - 1, size - 1) * nonsingleton_partitions(elements - size, blocks - 1)
        for size in range(2, elements - 2 * (blocks - 1) + 1)
    )


def binary_partition_counts(n):
    """Count [1,3) bars by degree using disjoint triples and leftover partitions."""
    highest_power = 1 << (n.bit_length() - 1)
    upper = n - highest_power
    full = highest_power - 1
    counts = Counter()
    for first in range(1, upper + 1):
        for second in range(first + 1, upper + 1):
            if first & second:
                continue
            available = full ^ (first | second)
            third = available
            while third:
                if second < third <= upper:
                    leftover = (available ^ third).bit_count()
                    for blocks in range(leftover // 2 + 1):
                        count = nonsingleton_partitions(leftover, blocks)
                        if count:
                            counts[2 + blocks] += count
                third = (third - 1) & available
    return counts


def verify():
    last_n = 63
    checked = 0
    for n in range(1, last_n + 1):
        bars = barcode(2, n, 3)
        observed = {degree: count for (degree, birth, death), count in bars.items() if (birth, death) == (1, 3)}
        expected = dict(binary_partition_counts(n))
        if observed != expected:
            raise AssertionError(f"n={n}: barcode {observed}, partitions {expected}")
        for (degree, birth, death), count in bars.items():
            if birth == 0 and death != 1:
                raise AssertionError(f"n={n}: {count} degree-{degree} bars from zero die at {death}")
        checked += 1

    for base in (3, 4, 5):
        for n in range(1, 21):
            limit = base - 1
            for (degree, birth, death), count in barcode(base, n, limit).items():
                if birth <= base - 2 and death != birth + 1:
                    raise AssertionError(f"base={base}, n={n}: {count} degree-{degree} bars [{birth},{death})")
            checked += 1
    print(f"Checked {checked} filtrations. Binary [1,3) counts agree in all degrees for 1 <= n <= {last_n}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("barcode", help="compute an individual truncated barcode")
    show.add_argument("base", type=int)
    show.add_argument("n", type=int)
    show.add_argument("limit", type=int)
    commands.add_parser("verify", help="check the partition count and lifetime theorems")
    args = parser.parse_args()
    if args.command == "verify":
        verify()
        return
    if args.base < 2 or args.n < 1 or args.limit < 0:
        parser.error("requires base >= 2, n >= 1, and limit >= 0")
    bars = barcode(args.base, args.n, args.limit)
    for (degree, birth, death), count in sorted(bars.items(), key=bar_order):
        if death is None:
            print(f"H{degree} born at {birth}, alive through {args.limit} x {count}")
        else:
            print(f"H{degree} [{birth},{death}) x {count}")


def bar_order(item):
    degree, birth, death = item[0]
    return degree, birth, float("inf") if death is None else death


if __name__ == "__main__":
    main()
