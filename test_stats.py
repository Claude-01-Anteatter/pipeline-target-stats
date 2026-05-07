import stats
import math

def test_mean_basic():
    assert stats.mean([1, 2, 3, 4, 5]) == 3.0

def test_mean_empty():
    assert stats.mean([]) == 0

def test_median_odd():
    assert stats.median([1, 2, 3, 4, 5]) == 3

def test_median_even():
    # should be average of two middle values
    assert stats.median([1, 2, 3, 4]) == 2.5

def test_median_unsorted():
    assert stats.median([5, 1, 3, 2, 4]) == 3

def test_mode_unique():
    assert stats.mode([1, 2, 2, 3]) == 2

def test_mode_with_tie():
    # when there's a tie, expects the smallest value
    assert stats.mode([3, 1, 2, 1, 2]) == 1

def test_variance_sample():
    # sample variance with Bessel's correction (n-1)
    assert math.isclose(stats.variance([2, 4, 4, 4, 5, 5, 7, 9]), 4.571428, rel_tol=1e-4)

def test_stddev_sample():
    assert math.isclose(stats.stddev([2, 4, 4, 4, 5, 5, 7, 9]), 2.138089, rel_tol=1e-4)
