import numpy as np
from sklearn.linear_model import LinearRegression
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class DemandForecaster:
    def __init__(self):
        self.model = LinearRegression()
        self.history_len = 0

    def train(self, historical_demand: List[float]):
        """Trains the model on a simple time series of demand."""
        logger.info(f"Training forecaster with {len(historical_demand)} data points")
        if len(historical_demand) < 2:
            logger.warning("Insufficient data for training. At least 2 points required.")
            return False

        self.history_len = len(historical_demand)
        X = np.array(range(self.history_len)).reshape(-1, 1)
        y = np.array(historical_demand)
        self.model.fit(X, y)
        return True

    def predict(self, steps: int) -> List[float]:
        """Predicts future demand for N steps after the training data."""
        if self.history_len == 0:
            return []

        X_future = np.array(range(self.history_len, self.history_len + steps)).reshape(-1, 1)
        predictions = self.model.predict(X_future)
        return predictions.tolist()

class SimpleOptimizer:
    @staticmethod
    def forecast_next(history: List[float]) -> float:
        """Simple moving average forecast."""
        if not history:
            return 0.0
        return sum(history[-3:]) / min(len(history), 3)

    @staticmethod
    def optimize_route(distances: Dict[str, float]) -> str:
        """Mock optimization that returns the shortest distance key."""
        if not distances:
            return ""
        return min(distances, key=distances.get)
