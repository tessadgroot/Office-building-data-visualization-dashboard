import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Reader:
    # Give the folder path so all files are added.
    def CSV_file_reader(self,folderpath: str):

        # Reading all csv files.       
        try:
            self.raw_data_co2 = pd.read_csv(folderpath + r'\co2.csv',header=None)
            self.raw_data_co2.columns = ['timestamp','co2']
        except FileNotFoundError:
            logger.warning('co2 file is not found and not added to the dataframe.')
            raise FileNotFoundError('co2 file is not found and not added to the dataframe.')
        except Exception as e:
            raise Exception('The following error occured for the co2 file: %s',e)
        
        try:
            self.raw_data_hum = pd.read_csv(folderpath + r'\humidity.csv',header=None)
            self.raw_data_hum.columns = ['timestamp','humidity']
        except FileNotFoundError:
            logger.warning('humidity file is not found and not added to the dataframe.')
            raise FileNotFoundError('humidity file is not found and not added to the dataframe.')
        except Exception as e:
            raise Exception('The following error occured for the humidity file: %s',e)
        
        try:
            self.raw_data_light = pd.read_csv(folderpath + r'\light.csv',header=None)
            self.raw_data_light.columns = ['timestamp','light']
        except FileNotFoundError:
            logger.warning('light file is not found and not added to the dataframe.')
            raise FileNotFoundError('light file is not found and not added to the dataframe.')            
        except Exception as e:
            raise Exception('The following error occured for the light file: %s',e)
 
        try:
            self.raw_data_pir = pd.read_csv(folderpath + r'\pir.csv',header=None)
            self.raw_data_pir.columns = ['timestamp','pir']
        except FileNotFoundError:
            logger.warning('pir file is not found and not added to the dataframe.')
            raise FileNotFoundError('pir file is not found and not added to the dataframe.')
        except Exception as e:
            raise Exception('The following error occured for the pir file: %s',e)
 
        try:
            self.raw_data_temp = pd.read_csv(folderpath + r"\temperature.csv",header=None)
            self.raw_data_temp.columns = ['timestamp','temperature']
        except FileNotFoundError:
            logger.warning('temperature file is not found and not added to the dataframe.')
            raise FileNotFoundError('temperature file is not found and not added to the dataframe.')
        except Exception as e:
            raise Exception('The following error occured for the temperature file: %s',e)
        
        #Calculating the mean value per min and combining the data in to one dataframe.
        self.raw_data_temp['timestamp'] = pd.to_datetime(self.raw_data_temp['timestamp'],unit='s')
        self.raw_data_temp = self.raw_data_temp.set_index('timestamp').resample("1min").mean()
        self.raw_data_hum['timestamp'] = pd.to_datetime(self.raw_data_hum['timestamp'],unit='s')
        self.raw_data_hum = self.raw_data_hum.set_index('timestamp').resample("1min").mean()
        self.raw_data_co2['timestamp'] = pd.to_datetime(self.raw_data_co2['timestamp'],unit='s')
        self.raw_data_co2 = self.raw_data_co2.set_index('timestamp').resample("1min").mean()
        self.raw_data_light['timestamp'] = pd.to_datetime(self.raw_data_light['timestamp'],unit='s')
        self.raw_data_light = self.raw_data_light.set_index('timestamp').resample("1min").mean()
        self.raw_data_pir['timestamp'] = pd.to_datetime(self.raw_data_pir['timestamp'],unit='s')
        self.raw_data_pir = self.raw_data_pir.set_index('timestamp').resample("1min").mean()

        raw_data = self.raw_data_temp.join(self.raw_data_hum).join(self.raw_data_co2).join(self.raw_data_light).join(self.raw_data_pir)
        raw_data = raw_data.round(2)
        raw_data = raw_data.dropna(how='any')
        raw_data = raw_data.reset_index()
        return raw_data

