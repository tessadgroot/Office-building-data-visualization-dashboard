import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Outliers:
    def remove_outliers(self, df: pd.DataFrame):
        processed_data = df.copy()

        # Calculating the boundaries for the temp outliers
        Temp_Q1 = processed_data["temperature"].quantile(0.25)
        Temp_Q3 = processed_data["temperature"].quantile(0.75)

        Temp_IQR = Temp_Q3 - Temp_Q1

        Temp_low_bound = Temp_Q1 - 1.5 * Temp_IQR
        Temp_high_bound = Temp_Q3 + 1.5 * Temp_IQR

        # Calculating the boundaries for the hum outliers
        Hum_Q1 = processed_data['humidity'].quantile(0.25)
        Hum_Q3 = processed_data['humidity'].quantile(0.75)

        Hum_IQR = Hum_Q3 - Hum_Q1

        Hum_low_bound = Hum_Q1 - 1.5 * Hum_IQR
        Hum_high_bound = Hum_Q3 + 1.5 * Hum_IQR

        # Calculating the boundaries for the co2 outliers
        co2_Q1 = processed_data['co2'].quantile(0.25)
        co2_Q3 = processed_data['co2'].quantile(0.75)

        co2_IQR = co2_Q3 - co2_Q1

        co2_low_bound = co2_Q1 - 1.5 * co2_IQR
        co2_high_bound = co2_Q3 + 1.5 * co2_IQR

        processed_data['temp_outlier'] = ((processed_data['temperature'] < Temp_low_bound) | (processed_data['temperature']>Temp_high_bound))
        processed_data['hum_outlier'] = ((processed_data['humidity']<Hum_low_bound) | (processed_data['humidity']>Hum_high_bound))
        processed_data['co2_outlier'] = ((processed_data['co2']<co2_low_bound)| (processed_data['co2']>co2_high_bound))

        # Removing outliers from data 
        clean_data = processed_data[processed_data.temp_outlier == False]
        clean_data = clean_data[clean_data.hum_outlier == False]
        clean_data = clean_data[clean_data.co2_outlier == False]
        clean_data.pop('temp_outlier')
        clean_data.pop('hum_outlier')  
        clean_data.pop('co2_outlier')

        outliers_removed = len(processed_data['temperature'])-len(clean_data['temperature'])
        logger.info('There are %s outliers removed from the dataset',outliers_removed)

        return clean_data

            