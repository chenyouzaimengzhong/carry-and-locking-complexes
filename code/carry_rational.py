"""Compare reduced Betti numbers over Q and F_2 at carry levels 1 and 2."""

import argparse
from collections import Counter
from math import gcd

from carry_persistence import barcode, filtered_faces


def add_column(column, pivots):
    """Return whether a sparse integer column increases the rank over Q."""
    while column:
        row = max(column)
        previous = pivots.get(row)
        if previous is None:
            divisor = gcd(*column.values())
            if divisor != 1:
                column = {index: value // divisor for index, value in column.items()}
            pivots[row] = column
            return True

        current_coefficient = column[row]
        pivot_coefficient = previous[row]
        divisor = gcd(current_coefficient, pivot_coefficient)
        # Multiplying the current column by a nonzero integer preserves its span
        # together with earlier columns over Q.
        scale = pivot_coefficient // divisor
        multiplier = current_coefficient // divisor
        if scale != 1:
            column = {index: scale * value for index, value in column.items()}
        for index, value in previous.items():
            coefficient = column.get(index, 0) - multiplier * value
            if coefficient:
                column[index] = coefficient
            else:
                del column[index]
    return False


def rational_betti(faces, limit):
    """Return reduced Betti numbers for each level of a birth-ordered face list."""
    counts = [Counter() for _ in range(limit + 1)]
    ranks = [Counter() for _ in range(limit + 1)]
    pivots_by_degree = {}
    for birth, size, mask in faces:
        degree = size - 1
        counts[birth][degree] += 1

        # Delete vertices in increasing order for the oriented boundary. The
        # singleton boundary is the empty mask in the augmented chain complex.
        column = {}
        vertices = mask
        sign = 1
        while vertices:
            vertex = vertices & -vertices
            column[mask ^ vertex] = sign
            sign = -sign
            vertices ^= vertex

        pivots = pivots_by_degree.setdefault(degree, {})
        if add_column(column, pivots):
            ranks[birth][degree] += 1

    cumulative_counts = Counter()
    cumulative_ranks = Counter()
    betti = []
    for new_counts, new_ranks in zip(counts, ranks):
        cumulative_counts.update(new_counts)
        cumulative_ranks.update(new_ranks)
        level_betti = Counter()
        for degree, count in cumulative_counts.items():
            dimension = count - cumulative_ranks[degree] - cumulative_ranks[degree + 1]
            if dimension:
                level_betti[degree] = dimension
        betti.append(level_betti)
    return betti


def compare(base, n):
    """Return pairs (Q Betti, F_2 Betti) for K_1 and K_2."""
    rational = rational_betti(filtered_faces(base, n, 2), 2)
    bars = barcode(base, n, 2)
    comparisons = []
    for level in (1, 2):
        binary = Counter()
        for (degree, birth, death), multiplicity in bars.items():
            if birth <= level and (death is None or level < death):
                binary[degree] += multiplicity
        comparisons.append((rational[level], binary))
    return comparisons


def verify():
    mismatches = 0
    for base, last_n in ((2, 63), (3, 30), (5, 30)):
        matching = 0
        for n in range(1, last_n + 1):
            for level, (rational, binary) in enumerate(compare(base, n), start=1):
                if rational == binary:
                    matching += 1
                else:
                    mismatches += 1
                    print(f"base={base}, n={n}, K_{level}: "
                          f"Q={dict(sorted(rational.items()))}, F_2={dict(sorted(binary.items()))}")
        print(f"base={base}, 1 <= n <= {last_n}: {matching}/{2 * last_n} layers agree")
    print(f"Layers with differing Betti numbers: {mismatches}")
    return int(mismatches > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("betti", help="compare two layers for a given base and n")
    show.add_argument("base", type=int)
    show.add_argument("n", type=int)
    commands.add_parser("verify", help="check the full comparison range")
    args = parser.parse_args()
    if args.command == "verify":
        return verify()
    if args.base < 2 or args.n < 1:
        parser.error("requires base >= 2 and n >= 1")
    for level, (rational, binary) in enumerate(compare(args.base, args.n), start=1):
        print(f"K_{level}: Q={dict(sorted(rational.items()))}, F_2={dict(sorted(binary.items()))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
