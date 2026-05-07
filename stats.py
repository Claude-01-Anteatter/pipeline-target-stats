def mean(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def median(numbers):
    if not numbers:
        return 0
    s = sorted(numbers)
    n = len(s)
    # bug: returns wrong index for even-length lists
    return s[n // 2]

def mode(numbers):
    if not numbers:
        return None
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1
    # bug: returns the first item with max count, but iteration order
    # may not match what tests expect with ties
    max_count = max(counts.values())
    for n in numbers:
        if counts[n] == max_count:
            return n
    return None

def variance(numbers):
    if len(numbers) < 2:
        return 0
    m = mean(numbers)
    # bug: uses population variance (n) but tests expect sample variance (n-1)
    return sum((x - m) ** 2 for x in numbers) / len(numbers)

def stddev(numbers):
    return variance(numbers) ** 0.5
