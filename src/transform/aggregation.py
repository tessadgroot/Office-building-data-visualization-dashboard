import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Aggregation:
    # Calculating the average on the highest 5 temperature values
    def mean_temp_max5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='temperature')
        highest_temp_5 = processed_data['temperature'][:-5]

        mean_temp_max =highest_temp_5.mean()

        return mean_temp_max

    # Calculating the average on the lowest 5 temperature values
    def mean_temp_min5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='temperature')        
        lowest_temp_5 = processed_data['temperature'][:4]

        mean_temp_min = lowest_temp_5.mean()
        
        return mean_temp_min
    
    # Calculating the average on the highest 5 humidity values
    def mean_hum_max5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='humidity')
        highest_hum_5 = processed_data['humidity'][:-5]

        mean_hum_max =highest_hum_5.mean()

        return mean_hum_max

    # Calculating the average on the lowest 5 humidity values
    def mean_hum_min5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='humidity')        
        lowest_hum_5 = processed_data['humidity'][:4]

        mean_hum_min = lowest_hum_5.mean()
        
        return mean_hum_min
    
    # Calculating the average on the highest 5 co2 values
    def mean_co2_max5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='co2')
        highest_co2_5 = processed_data['co2'][:-5]

        mean_co2_max =highest_co2_5.mean()

        return mean_co2_max

    # Calculating the average on the lowest 5 co2 values
    def mean_co2_min5(self,df:pd.DataFrame):
        processed_data = df.copy()
        processed_data = processed_data.sort_values(by='co2')        
        lowest_co2_5 = processed_data['co2'][:4]

        mean_co2_min = lowest_co2_5.mean()
        
        return mean_co2_min