from src.reader.reader import Reader
from src.transform.outliers import Outliers
from src.transform.aggregation import Aggregation
from src.load.load import Load
from pathlib import Path
import logging

# Create a logging configuration.
logging.basicConfig(level=logging.INFO)

# Create the right path to look at the CSV files.
BASE_DIR = Path(__file__).resolve().parents[0]
RAW_DATA_415 = BASE_DIR / "data" / "raw" / "415" 
RAW_DATA_562 = BASE_DIR / "data" / "raw" / "562"

# Read files and create a dataframe.
raw_data_415 = Reader().CSV_file_reader(RAW_DATA_415)
raw_data_562 = Reader().CSV_file_reader(RAW_DATA_562)

# Remove outliers from dataframe.
clean_data_415 = Outliers().remove_outliers(raw_data_415)
clean_data_562 = Outliers().remove_outliers(raw_data_562)

# Calculate some aggregations.
mean_aggr = Aggregation()
temp_mean_max_415 = mean_aggr.mean_max5(clean_data_415, 'temperature')
co2_mean_max_415 = mean_aggr.mean_max5(clean_data_415, 'co2')
hum_mean_min_415 = mean_aggr.mean_min5(clean_data_415, 'humidity')

print(f"Average of highest 5 temperatures (Room 415): {temp_mean_max_415:.2f} °C")
print(f"Average of highest 5 CO2s (Room 415): {co2_mean_max_415:.2f} ppm")
print(f"Average of highest 5 humidities (Room 415): {hum_mean_min_415:.2f} %")

temp_mean_max_562 = mean_aggr.mean_max5(clean_data_562, 'temperature')
co2_mean_max_562 = mean_aggr.mean_max5(clean_data_562, 'co2')
hum_mean_min_562 = mean_aggr.mean_min5(clean_data_562, 'humidity')

print(f"Average of highest 5 temperatures (Room 562): {temp_mean_max_562:.2f} °C")
print(f"Average of highest 5 CO2s (Room 562): {co2_mean_max_562:.2f} ppm")
print(f"Average of highest 5 humidities (Room 562): {hum_mean_min_562:.2f} %")

# Load files in to the SQL database office-building-data
load_df = Load()

load_df.load_file_inSQL(clean_data_415,'room_415')

load_df.load_file_inSQL(clean_data_562,'room_562')
