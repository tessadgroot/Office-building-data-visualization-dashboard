import pandas as pd
import sqlalchemy as sql
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class Load:
    def load_file_inSQL(self, df: pd.DataFrame, tablename: str):

        PROJECT_ROOT = Path(__file__).resolve().parents[2]
        DB_PATH = PROJECT_ROOT / "data" / "processed" / "office_building_data.db"
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        engine = sql.create_engine(f"sqlite:///{DB_PATH}")

        # Zorg dat timestamp datetime is
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        # Bestaat de tabel al?
        if engine.dialect.has_table(engine.connect(), tablename):
            existing = pd.read_sql(
                f"SELECT timestamp FROM {tablename}",
                engine,
                parse_dates=["timestamp"]
            )

            df = df[~df["timestamp"].isin(existing["timestamp"])]

            logger.info("Adding %s new rows", len(df))

        if not df.empty:
            df.to_sql(tablename, engine, if_exists="append", index=False)
        else:
            logger.info("No new data to add")

        engine.dispose()
