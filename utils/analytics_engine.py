# # utils/analytics_engine.py

# import pandas as pd


# class AnalyticsEngine:
#     """Computes performance analytics over a trades DataFrame."""

#     def __init__(self, trades_df: pd.DataFrame) -> None:
#         self.df = trades_df.copy()
#         if not self.df.empty:
#             self.df["cumulative_r"] = self.df["actual_r"].cumsum()

#     def _is_empty(self) -> bool:
#         return self.df.empty

#     def win_rate(self) -> float:
#         """Percentage of trades with a positive actual R."""
#         if self._is_empty():
#             return 0.0
#         wins = (self.df["actual_r"] > 0).sum()
#         return round((wins / len(self.df)) * 100, 2)

#     def expectancy(self) -> float:
#         """Expected R per trade: (win_rate × avg_win) + (loss_rate × avg_loss)."""
#         if self._is_empty():
#             return 0.0
#         avg_win = self.df.loc[self.df["actual_r"] > 0, "actual_r"].mean() or 0.0
#         avg_loss = self.df.loc[self.df["actual_r"] < 0, "actual_r"].mean() or 0.0
#         win_rate = self.win_rate() / 100
#         return round((win_rate * avg_win) + ((1 - win_rate) * avg_loss), 3)

#     def max_drawdown(self) -> float:
#         """Maximum peak-to-trough decline in cumulative R."""
#         if self._is_empty():
#             return 0.0
#         cumulative = self.df["cumulative_r"]
#         drawdown = cumulative - cumulative.cummax()
#         return round(drawdown.min(), 2)

#     def total_r(self) -> float:
#         """Sum of all actual R values."""
#         if self._is_empty():
#             return 0.0
#         return round(self.df["actual_r"].sum(), 2)

# utils/analytics_engine.py

import pandas as pd


class AnalyticsEngine:
    """Computes performance analytics over a trades DataFrame."""

    def __init__(self, trades_df: pd.DataFrame) -> None:
        self.df = trades_df.copy()
        if not self.df.empty:
            self.df["cumulative_r"] = self.df["actual_r"].cumsum()

    def _is_empty(self) -> bool:
        return self.df.empty

    def win_rate(self) -> float:
        """Percentage of trades with a positive actual R."""
        if self._is_empty():
            return 0.0
        wins = (self.df["actual_r"] > 0).sum()
        return round((wins / len(self.df)) * 100, 2)

    def expectancy(self) -> float:
        """Expected R per trade: (win_rate × avg_win) + (loss_rate × avg_loss)."""
        if self._is_empty():
            return 0.0
        avg_win = self.df.loc[self.df["actual_r"] > 0, "actual_r"].mean() or 0.0
        avg_loss = self.df.loc[self.df["actual_r"] < 0, "actual_r"].mean() or 0.0
        win_rate = self.win_rate() / 100
        return round((win_rate * avg_win) + ((1 - win_rate) * avg_loss), 3)

    def max_drawdown(self) -> float:
        """Maximum peak-to-trough decline in cumulative R."""
        if self._is_empty():
            return 0.0
        cumulative = self.df["cumulative_r"]
        drawdown = cumulative - cumulative.cummax()
        return round(drawdown.min(), 2)

    def total_r(self) -> float:
        """Sum of all actual R values."""
        if self._is_empty():
            return 0.0
        return round(self.df["actual_r"].sum(), 2)

    def profit_factor(self) -> float:
        """Gross profit / gross loss. >1 means net profitable."""
        if self._is_empty():
            return 0.0
        gross_profit = self.df.loc[self.df["actual_r"] > 0, "actual_r"].sum()
        gross_loss = abs(self.df.loc[self.df["actual_r"] < 0, "actual_r"].sum())
        if gross_loss == 0:
            return 0.0
        return round(gross_profit / gross_loss, 2)

    def sharpe_ratio(self) -> float:
        """Simple R-based Sharpe ratio (mean / std of actual_r)."""
        if self._is_empty() or len(self.df) < 2:
            return 0.0
        mean_r = self.df["actual_r"].mean()
        std_r = self.df["actual_r"].std()
        if std_r == 0:
            return 0.0
        return round(mean_r / std_r, 2)

    def stats_by_setup(self) -> pd.DataFrame:
        """Win rate and expectancy broken down by setup tag."""
        if self._is_empty() or "setup" not in self.df.columns:
            return pd.DataFrame()
        rows = []
        for setup, group in self.df.groupby("setup"):
            engine = AnalyticsEngine(group)
            rows.append({
                "Setup": setup,
                "Trades": len(group),
                "Win Rate %": engine.win_rate(),
                "Expectancy R": engine.expectancy(),
                "Total R": engine.total_r(),
            })
        return pd.DataFrame(rows).sort_values("Expectancy R", ascending=False)

    def stats_by_session(self) -> pd.DataFrame:
        """Win rate and expectancy broken down by session."""
        if self._is_empty() or "session" not in self.df.columns:
            return pd.DataFrame()
        rows = []
        for session, group in self.df.groupby("session"):
            engine = AnalyticsEngine(group)
            rows.append({
                "Session": session,
                "Trades": len(group),
                "Win Rate %": engine.win_rate(),
                "Expectancy R": engine.expectancy(),
                "Total R": engine.total_r(),
            })
        return pd.DataFrame(rows).sort_values("Expectancy R", ascending=False)