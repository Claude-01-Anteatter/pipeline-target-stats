def mean(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def median(numbers):
    if not numbers:
        return 0
    s = sorted(numbers)
    n = len(s)
    mid = n // 2
    if n % 2 == 0:
        return (s[mid - 1] + s[mid]) / 2
    return s[mid]

def mode(numbers):
    if not numbers:
        return None
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1
    # bug: returns the first item with max count, but iteration order
    # may not match what tests expect with ties
    max_count = max(counts.values())
    return min(n for n, c in counts.items() if c == max_count)

def variance(numbers):
    if len(numbers) < 2:
        return 0
    m = mean(numbers)
    return sum((x - m) ** 2 for x in numbers) / (len(numbers) - 1)

def stddev(numbers):
    return variance(numbers) ** 0.5
