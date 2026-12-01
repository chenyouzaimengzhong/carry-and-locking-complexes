"""Count the binary bars born at level 2 using the local obstruction rank formula."""

import argparse
from collections import defaultdict
from functools import cache
from itertools import combinations
from math import comb

from carry_persistence import barcode, binary_partition_counts, filtered_faces, nonsingleton_partitions


def boundary(mask):
    """Vertex-deletion masks, including the empty face for a singleton."""
    remaining = mask
    while remaining:
        vertex = remaining & -remaining
        yield mask ^ vertex
        remaining ^= vertex


def vertex_sum(mask):
    total = 0
    while mask:
        vertex = mask & -mask
        total += vertex.bit_length()
        mask ^= vertex
    return total


def insert(column, pivots):
    while column:
        leading = max(column)
        if leading not in pivots:
            pivots[leading] = column
            return
        column ^= pivots[leading]


def quotient(column, pivots):
    residue = set()
    while column:
        leading = max(column)
        if leading in pivots:
            column ^= pivots[leading]
        else:
            column.remove(leading)
            residue.add(leading)
    return residue


def second_layer_counts(n):
    """Return {degree: (short multiplicity, long multiplicity)} over F_2."""
    apex = 1 << (n.bit_length() - 1)
    apex_mask = 1 << (apex - 1)
    upper_row = 1 << n
    source = defaultdict(list)
    obstruction = set()
    target = defaultdict(list)

    for grade, size, mask in filtered_faces(2, n, 3):
        degree = size - 1
        if grade <= 2:
            source[degree].append(mask)
        if grade >= 2 and not (mask & apex_mask) and vertex_sum(mask) // apex == 3:
            target[degree].append(mask)
            if grade == 2:
                obstruction.add(mask)

    source_ranks = {}
    long_counts = {}
    for degree, faces in source.items():
        good_pivots = {}
        for face in faces:
            if face not in obstruction:
                insert(set(boundary(face)), good_pivots)

        lifts = {}
        stacked = {}
        for face in faces:
            if face in obstruction:
                residue = quotient(set(boundary(face)), good_pivots)
                insert(set(residue), lifts)
                insert({row | upper_row for row in residue} | {face}, stacked)

        local_rows = set(target[degree])
        target_ranks = {}
        for face in target[degree + 1]:
            column = local_rows.intersection(boundary(face))
            insert(set(column), target_ranks)
            insert(column, stacked)

        source_ranks[degree] = len(good_pivots) + len(lifts)
        long_counts[degree] = len(stacked) - len(lifts) - len(target_ranks)

    older = binary_partition_counts(n)
    result = {}
    for degree, faces in source.items():
        betti = len(faces) - source_ranks[degree] - source_ranks.get(degree + 1, 0)
        long = long_counts[degree]
        short = betti - older[degree] - long
        if min(short, long) < 0:
            raise ArithmeticError(f"negative multiplicity in degree {degree}")
        if short or long:
            result[degree] = (short, long)
    return result


def degree_two_count(n):
    """Count degree-two [2,4) bars directly from eligible pairs and triples."""
    apex = 1 << (n.bit_length() - 1)
    if apex == 1:
        return 0
    half = apex // 2
    eligible = range(1, n - apex + 1)
    count = 0
    for a, b in combinations(eligible, 2):
        low_a, low_b = a % half, b % half
        if low_a & low_b:
            continue
        unused = (half - 1) ^ (low_a | low_b)
        highs = a // half + b // half
        if (highs == 1 and unused == 0) or (highs == 2 and unused != 0):
            count += 1

    for a, b, c in combinations(eligible, 3):
        if a + b + c != apex - 1:
            continue
        if a.bit_count() + b.bit_count() + c.bit_count() == apex.bit_length():
            count += 1
    return count


@cache
def stirling(elements, blocks):
    if blocks == 0:
        return int(elements == 0)
    if elements < blocks:
        return 0
    return blocks * stirling(elements - 1, blocks) + stirling(elements - 1, blocks - 1)


@cache
def decorated_partitions(free, carrying):
    """Counts by number of ordinary non-singleton blocks for fixed carrying blocks."""
    return tuple(
        sum(
            comb(free, used) * stirling(used, carrying) * nonsingleton_partitions(free - used, blocks)
            for used in range(free + 1)
        )
        for blocks in range(free // 2 + 1)
    )


def long_partition_counts(n):
    """Count every [2,4) bar by partitions in the unique low carry column."""
    highest_bit = n.bit_length() - 1
    apex = 1 << highest_bit
    available = range(1, n - apex + 1)
    all_low_bits = apex - 1
    counts = defaultdict(int)
    for j in range(highest_bit):
        carry_bit = 1 << j
        internal = j + 1 < highest_bit
        forbidden = carry_bit << 1 if internal else 0
        high_count = 3 if internal else 2
        for high_parts in combinations(available, high_count):
            occupied = carry_bit | forbidden
            for part in high_parts:
                other_bits = part & ~carry_bit
                if other_bits & occupied:
                    break
                occupied |= other_bits
            else:
                free = (all_low_bits ^ occupied).bit_count()
                fixed = sum(bool(part & carry_bit) for part in high_parts)
                for singleton in (0, 1):
                    carrying = 3 - fixed - 2 * singleton
                    if carrying < 0 or carrying > free:
                        continue
                    minimum_degree = high_count + singleton + carrying - 1
                    for blocks, count in enumerate(decorated_partitions(free, carrying)):
                        if count:
                            counts[minimum_degree + blocks] += count
    return dict(counts)


def verify(last_n):
    for n in range(1, last_n + 1):
        bars = barcode(2, n, 4)
        expected = {
            degree: (bars[degree, 2, 3], bars[degree, 2, 4])
            for degree, birth, _ in bars
            if birth == 2
        }
        actual = second_layer_counts(n)
        if actual != expected:
            raise AssertionError(f"n={n}: local formula {actual}, full persistence {expected}")
        if actual.get(2, (0, 0))[1] != degree_two_count(n):
            raise AssertionError(f"n={n}: degree-two pair/triple count differs from persistence")
        long_bars = {degree: long for degree, (_, long) in actual.items() if long}
        if long_bars != long_partition_counts(n):
            raise AssertionError(f"n={n}: decorated-partition count differs from persistence")
    print(f"Local ranks match full persistence for 1 <= n <= {last_n}, all degrees.")
    print("Decorated partitions in all degrees and the degree-two pair/triple formula match every case.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("--verify", action="store_true", help="compare all sizes up to n")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("n must be positive")
    if args.verify:
        verify(args.n)
    else:
        for degree, (short, long) in sorted(second_layer_counts(args.n).items()):
            print(f"H{degree}: [2,3) x {short}, [2,4) x {long}")


if __name__ == "__main__":
    main()
