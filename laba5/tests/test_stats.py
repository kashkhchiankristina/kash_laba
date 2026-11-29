"""Тесты модуля num_series.stats (Вариант 1: дисперсия и СКО)."""
import math
import pytest
from num_series.stats import mean, median, spread, summarize


class TestMean:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1.0),
        ([1, 2, 3], 2.0),
        ([1, 2, 3, 4], 2.5),
        ([-5, 5], 0.0),
        ([0, 0, 0], 0.0),
    ])
    def test_basic(self, data, expected):
        assert mean(data) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1),
        ([1, 2, 3], 2),
        ([3, 1, 2], 2),
        ([1, 2, 3, 4], 2.5),
        ([-3, -1, -2], -2),
    ])
    def test_basic(self, data, expected):
        assert median(data) == pytest.approx(expected)

    def test_resistant_to_outlier(self):
        assert median([1, 2, 3, 4, 1000]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestSpread:
    @pytest.mark.parametrize("data,expected", [
        ([5], 0),
        ([1, 2, 3], 2),
        ([-10, 10], 20),
    ])
    def test_basic(self, data, expected):
        assert spread(data) == expected

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            spread([])


class TestSummarizeAndVarianceVariant1:
    """Проверка summarize(), выборочной дисперсии и СКО (Вариант 1)."""

    def test_keys(self):
        s = summarize([1, 2, 3, 4, 5])
        assert {"count", "mean", "median", "spread", "min", "max", "variance", "stdev"}.issubset(set(s))

    @pytest.mark.parametrize("data,exp_var,exp_std", [
        ([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0], 4.571428571428571, math.sqrt(4.571428571428571)),
        ([10.0, 20.0, 30.0], 100.0, 10.0),
        ([-4.0, -2.0, 0.0, 2.0, 4.0], 10.0, math.sqrt(10.0)),
    ])
    def test_variance_and_stdev_manual_cases(self, data, exp_var, exp_std):
        s = summarize(data)
        assert s["variance"] == pytest.approx(exp_var)
        assert s["stdev"] == pytest.approx(exp_std)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            summarize([])
