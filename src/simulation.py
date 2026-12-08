"""Vectorized GBM Monte Carlo baseline; not a replica of the source LP model."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class GBMConfig:
    s0: float = 1.0
    mu: float = 0.0
    sigma: float = 0.8
    horizon: float = 1.0
    steps: int = 252
    paths: int = 20_000
    seed: int = 42


def simulate_gbm(config: GBMConfig) -> np.ndarray:
    """Return a paths x (steps + 1) matrix of GBM price paths."""
    if config.s0 <= 0:
        raise ValueError("s0 must be positive")
    if config.sigma < 0 or config.horizon <= 0:
        raise ValueError("sigma must be non-negative and horizon positive")
    if config.steps < 1 or config.paths < 1:
        raise ValueError("steps and paths must be positive")

    rng = np.random.default_rng(config.seed)
    dt = config.horizon / config.steps
    z = rng.standard_normal((config.paths, config.steps))
    increments = (
        (config.mu - 0.5 * config.sigma**2) * dt
        + config.sigma * np.sqrt(dt) * z
    )
    log_prices = np.concatenate(
        [
            np.full((config.paths, 1), np.log(config.s0)),
            np.log(config.s0) + np.cumsum(increments, axis=1),
        ],
        axis=1,
    )
    return np.exp(log_prices)


def summarize_terminal_prices(paths: np.ndarray) -> dict[str, float]:
    if paths.ndim != 2 or paths.shape[1] < 2:
        raise ValueError("paths must be a 2D array with at least two time points")
    terminal = paths[:, -1]
    return {
        "mean": float(np.mean(terminal)),
        "median": float(np.median(terminal)),
        "std": float(np.std(terminal, ddof=1)),
        "q05": float(np.quantile(terminal, 0.05)),
        "q95": float(np.quantile(terminal, 0.95)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paths", type=int, default=20_000)
    parser.add_argument("--steps", type=int, default=252)
    parser.add_argument("--mu", type=float, default=0.0)
    parser.add_argument("--sigma", type=float, default=0.8)
    parser.add_argument("--horizon", type=float, default=1.0)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    config = GBMConfig(
        mu=args.mu,
        sigma=args.sigma,
        horizon=args.horizon,
        steps=args.steps,
        paths=args.paths,
        seed=args.seed,
    )
    samples = simulate_gbm(config)
    for name, value in summarize_terminal_prices(samples).items():
        print(f"{name:>8}: {value:.6f}")


if __name__ == "__main__":
    main()
