"""Compare factorial-scaled draw recurrences with labeled-shoe enumeration."""
from functools import cache
from itertools import combinations, permutations, product
from math import factorial


def remove(counts, index):
    return tuple(n - (i == index) for i, n in enumerate(counts))


def reward(total, hole):
    return 3 if total == 5 + hole else (2 if total < 5 + hole else -2)


@cache
def ordinary(counts, total):
    n = sum(counts)
    if not n or total >= 5:
        return factorial(n) * reward(total, 0)
    return sum(c * ordinary(remove(counts, i), total + i + 1)
               for i, c in enumerate(counts) if c)


@cache
def peek_values(counts, allowed, total):
    n = sum(counts)
    stand = factorial(n - 1) * sum(counts[i] * reward(total, i + 1) for i in allowed)
    if n == 1:
        return stand, stand, stand
    hit_once = multi = 0
    for i, count in enumerate(counts):
        if count:
            child_stand, _, child_multi = peek_values(remove(counts, i), allowed, total + i + 1)
            hit_once += count * child_stand
            multi += count * child_multi
    return stand, hit_once, (stand if total >= 5 else multi)


def enumeration(counts, total):
    cards = [i + 1 for i, count in enumerate(counts) for _ in range(count)]
    ordinary_sum = 0
    by_hole = {i + 1: [0, 0, 0, 0] for i in range(len(counts))}
    # permutations over repeated ranks includes each ordering of the physical cards.
    for order in permutations(cards):
        running = total
        for rank in order:
            if running >= 5:
                break
            running += rank
        ordinary_sum += reward(running, 0)
        hole, *draws = order
        running = total
        for rank in draws:
            if running >= 5:
                break
            running += rank
        row = by_hole[hole]
        row[0] += 1
        row[1] += reward(total, hole)
        row[2] += reward(total + (draws[0] if draws else 0), hole)
        row[3] += reward(running, hole)
    return ordinary_sum, by_hole


def main():
    ordinary_cases = peek_cases = information_gaps = 0
    for counts in product(range(4), repeat=3):
        n = sum(counts)
        if not 1 <= n <= 7:
            continue
        for total in (0, 3, 6):
            direct, by_hole = enumeration(counts, total)
            assert ordinary(counts, total) == direct
            ordinary_cases += 1
            for size in (1, 2, 3):
                for allowed in combinations(range(3), size):
                    a = sum(counts[i] for i in allowed)
                    if not a:
                        continue
                    weight, stand, hit_once, multi = (
                        sum(by_hole[i + 1][col] for i in allowed) for col in range(4)
                    )
                    assert weight == a * factorial(n - 1)
                    obtained = peek_values(counts, allowed, total)
                    assert obtained == (stand, hit_once, multi)
                    informed = sum(max(by_hole[i + 1][1:3]) for i in allowed)
                    assert max(obtained[:2]) <= informed
                    information_gaps += informed > max(obtained[:2])
                    peek_cases += 1
    assert information_gaps > 0
    print(f"{information_gaps} cases had a strict advantage from revealing the hole rank")
    print(f"{ordinary_cases} ordinary and {peek_cases} conditional cases passed")


if __name__ == "__main__":
    main()
