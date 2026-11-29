"""Интеграционные тесты CLI через subprocess (Вариант 1)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.py"


def run_cli(*args: str) -> subprocess.CompletedProcess:
    """Запустить main.py с аргументами и вернуть результат."""
    return subprocess.run(
        [sys.executable, str(MAIN), *args],
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=30,
    )


class TestCLI:
    def test_runs_successfully(self):
        r = run_cli("--n", "20", "--window", "3", "--seed", "1")
        assert r.returncode == 0, r.stderr
        assert "Среднее арифметическое" in r.stdout
        assert "Выборочная дисперсия" in r.stdout
        assert "Выборочное СКО" in r.stdout
        assert "SMA" in r.stdout

    def test_defaults_work(self):
        r = run_cli()
        assert r.returncode == 0, r.stderr

    def test_negative_test_flag_variant1(self):
        """Интеграционный тест краевого кейса Варианта 1 (--negative-test)."""
        r = run_cli("--n", "50", "--window", "5", "--negative-test")
        assert r.returncode == 0, r.stderr
        assert "[-100.0, 0.0)" in r.stdout

    def test_invalid_n_fails_gracefully(self):
        r = run_cli("--n", "-5")
        assert r.returncode == 1
        assert "Ошибка" in r.stderr

    def test_invalid_window_fails_gracefully(self):
        r = run_cli("--n", "10", "--window", "20")
        assert r.returncode == 1
        assert "Ошибка" in r.stderr

    def test_benchmark_flag(self):
        r = run_cli("--n", "50", "--window", "5", "--benchmark")
        assert r.returncode == 0, r.stderr
        assert "SMA list" in r.stdout and "SMA deque" in r.stdout
