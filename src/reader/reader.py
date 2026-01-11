from pathlib import Path
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Reader:
    def CSV_file_reader(self, folderpath: str) -> pd.DataFrame:
        folder = Path(folderpath)

        files = {
            "temperature": "temperature.csv",
            "humidity": "humidity.csv",
            "co2": "co2.csv",
            "light": "light.csv",
            "pir": "pir.csv",
        }

        dfs = []

        for col, file in files.items():
            path = folder / file
            if not path.exists():
                raise FileNotFoundError(f"{file} not found")

            df = pd.read_csv(path, header=None, names=["timestamp", col])
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s")
            df = df.set_index("timestamp").resample("1min").mean()
            dfs.append(df)

        data = pd.concat(dfs, axis=1)
        data = data.round(2).dropna().reset_index()

        return data