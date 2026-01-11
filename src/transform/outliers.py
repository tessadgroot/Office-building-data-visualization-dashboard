import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Outliers:
    def remove_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        clean = df.copy()

        for col in ["temperature", "humidity", "co2"]:
            q1 = clean[col].quantile(0.25)
            q3 = clean[col].quantile(0.75)
            iqr = q3 - q1
            low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr

            clean = clean[(clean[col] >= low) & (clean[col] <= high)]

        logger.info("Removed %s outliers", len(df) - len(clean))
        return clean