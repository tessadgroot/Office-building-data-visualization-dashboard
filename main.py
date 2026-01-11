from src.reader.reader import Reader
from src.transform.outliers import Outliers
from src.transform.aggregation import Aggregation
from src.load.load import Load
import logging

logging.basicConfig(
    filename='office_building_data_visualization_dashboard',
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
read_data = Reader()
raw_data = read_data.CSV_file_reader(r'C:\Users\Tessa\office-building-data-visualization-dashboard\data\raw\415')

remove_outliers = Outliers()
processed_data = remove_outliers.remove_outliers(raw_data)

print(processed_data.head())

temp_mean = Aggregation()

temp_max_mean = temp_mean.mean_temp_max5(processed_data)
temp_min_mean = temp_mean.mean_temp_min5(processed_data)

print(temp_max_mean,temp_min_mean)

load_data = Load()
load_data.load_file_inSQL(processed_data,'room_415')

print(processed_data['timestamp'])

