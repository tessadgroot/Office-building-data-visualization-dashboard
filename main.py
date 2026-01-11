from src.reader.reader import Reader
from src.transform.outliers import Outliers
from src.transform.aggregation import Aggregation
from src.load.load import Load
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

BASE_DIR = Path(__file__).resolve().parents[0]
RAW_DATA = BASE_DIR / "data" / "raw" / "415" 

df = Reader().CSV_file_reader(RAW_DATA)
df = Outliers().remove_outliers(df)

agg = Aggregation()
print(agg.mean_max5(df, "temperature"))
print(agg.mean_min5(df, "temperature"))

Load().load_file_inSQL(df, "room_415")
