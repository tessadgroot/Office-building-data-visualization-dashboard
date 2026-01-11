import pandas as pd
import sqlalchemy as sql
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import logging
from pathlib import Path



logger = logging.getLogger(__name__)

class Load:
    def load_file_inSQL(self,df:pd.DataFrame,tablename: str):
        df = df.reset_index()

        PROJECT_ROOT = Path(__file__).resolve().parents[2]
        DB_PATH = PROJECT_ROOT / "data" / "processed" / "office_building_data.db"
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        engine = sql.create_engine(f"sqlite:///{DB_PATH}", echo=True)
        
        Base = declarative_base()
        
        class Measurement(Base):
            __tablename__ = tablename

            id = sql.Column(sql.Integer, primary_key=True, autoincrement=True)
            timestamp = sql.Column(sql.DateTime, nullable=False, unique=True)
            temperature = sql.Column(sql.Float)
            humidity = sql.Column(sql.Float)
            co2 = sql.Column(sql.Float)
            light = sql.Column(sql.Float)
            pir = sql.Column(sql.Float)
            
            logger.info('Database created with table: %s',tablename)

        Base.metadata.create_all(engine)
        
        try:
            df.to_sql(tablename,engine,if_exists='append',index=False)
        except Exception as e:
            logger.info('No new data to add to table')
        engine.dispose()
