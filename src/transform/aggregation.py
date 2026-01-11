import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Aggregation:
    def mean_max5(self, df: pd.DataFrame, column: str) -> float:
        return df[column].nlargest(5).mean()

    def mean_min5(self, df: pd.DataFrame, column: str) -> float:
        return df[column].nsmallest(5).mean()