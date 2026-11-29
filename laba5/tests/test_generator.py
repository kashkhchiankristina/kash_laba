"""Тесты модуля num_series.generator (Вариант 1)."""
import pytest
from num_series.generator import uniform_series


class TestUniformSeries:
    @pytest.mark.parametrize("n", [1, 5, 100, 1000])
    def test_length_and_type(self, n):
        data = uniform_series(n=n, seed=1)
        assert len(data) == n
        assert all(isinstance(x, float) for x in data)

    def test_reproducible_with_seed(self):
        assert uniform_series(20, seed=42) == uniform_series(20, seed=42)

    def test_different_seeds_differ(self):
        assert uniform_series(20, seed=1) != uniform_series(20, seed=2)

    def test_within_default_bounds(self):
        data = uniform_series(100, low=0.0, high=100.0, seed=0)
        assert all(0.0 <= x < 100.0 for x in data)

    def test_negative_bounds_edge_case(self):
        """Краевой кейс Варианта 1: диапазон [-100, 0)."""
        data = uniform_series(100, low=-100.0, high=0.0, seed=7)
        assert all(-100.0 <= x < 0.0 for x in data)

    @pytest.mark.parametrize("bad_n", [0, -1, -100, 3.5, "abc", None])
    def test_invalid_n_raises(self, bad_n):
        with pytest.raises((ValueError, TypeError)):
            uniform_series(bad_n)

    def test_low_ge_high_raises(self):
        with pytest.raises(ValueError):
            uniform_series(5, low=10, high=5)
