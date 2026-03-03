# # utils/monte_carlo.py

# import numpy as np


# def run_monte_carlo(r_values: list | np.ndarray, simulations: int = 1000) -> np.ndarray | None:
#     """
#     Run Monte Carlo simulation on a sequence of R values.

#     Each simulation resamples the R values with replacement and computes
#     the cumulative equity curve. Returns an array of shape (simulations, n_trades),
#     or None if r_values is empty.
#     """
#     r_values = np.asarray(r_values)
#     if r_values.size == 0:
#         return None

#     samples = np.random.choice(r_values, size=(simulations, len(r_values)), replace=True)
#     return np.cumsum(samples, axis=1)


# utils/monte_carlo.py

import numpy as np


def run_monte_carlo(
    r_values: list | np.ndarray,
    simulations: int = 1000,
) -> np.ndarray | None:
    """
    Run a vectorised Monte Carlo simulation on a sequence of R values.

    Resamples r_values with replacement for each simulation and returns
    cumulative equity curves as an array of shape (simulations, n_trades).
    Returns None if r_values is empty.
    """
    r_values = np.asarray(r_values, dtype=float)
    if r_values.size == 0:
        return None

    samples = np.random.choice(r_values, size=(simulations, len(r_values)), replace=True)
    return np.cumsum(samples, axis=1)


def monte_carlo_summary(results: np.ndarray) -> dict:
    """
    Summarise Monte Carlo results at the final trade.

    Returns:
        median_r   — median final equity across simulations
        p10_r      — 10th percentile (bad scenario)
        p90_r      — 90th percentile (good scenario)
        ruin_rate  — % of simulations that went below 0 at any point
    """
    final = results[:, -1]
    ruin = (results.min(axis=1) < 0).mean() * 100

    return {
        "median_r": round(float(np.median(final)), 2),
        "p10_r": round(float(np.percentile(final, 10)), 2),
        "p90_r": round(float(np.percentile(final, 90)), 2),
        "ruin_rate": round(float(ruin), 1),
    }