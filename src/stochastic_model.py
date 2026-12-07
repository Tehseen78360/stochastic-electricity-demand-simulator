"""Monte Carlo electricity sales forecasting using historical LESCO annual growth rates."""
import numpy as np
import pandas as pd

def simulate_demand(history: pd.DataFrame, years_ahead: int = 5,
                    simulations: int = 5000, seed: int = 42,
                    method: str = "Bootstrap"):
    """Return (paths, summary). Values are annual energy sales in GWh.

    Bootstrap resamples observed annual log-growth rates. Normal method samples
    from a normal distribution fitted to those rates. This is an illustrative
    stochastic model, not an official LESCO forecast.
    """
    values = history["energy_sales_gwh"].dropna().astype(float).to_numpy()
    if len(values) < 3 or np.any(values <= 0):
        raise ValueError("At least three positive historical annual sales values are required.")
    growth = np.diff(np.log(values))
    rng = np.random.default_rng(seed)
    if method == "Normal":
        shocks = rng.normal(growth.mean(), growth.std(ddof=1), size=(simulations, years_ahead))
    else:
        shocks = rng.choice(growth, size=(simulations, years_ahead), replace=True)
    paths = np.empty((simulations, years_ahead + 1))
    paths[:, 0] = values[-1]
    for t in range(years_ahead):
        paths[:, t+1] = paths[:, t] * np.exp(shocks[:, t])
    summary = pd.DataFrame({
        "year_step": np.arange(0, years_ahead + 1),
        "p05": np.percentile(paths, 5, axis=0),
        "median": np.percentile(paths, 50, axis=0),
        "p95": np.percentile(paths, 95, axis=0),
        "mean": paths.mean(axis=0)
    })
    return paths, summary\n