import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import logging

class DataStorage:
    def __init__(self, output_path="data/raw_tweets/"):
        self.output_path = output_path
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    def save_to_parquet(self, df, filename):
        if df.empty:
            logging.warning("DataFrame is empty. Nothing to save.")
            return

        table = pa.Table.from_pandas(df)
        output_file = f"{self.output_path}{filename}.parquet"

        try:
            pq.write_table(table, output_file)
            logging.info(f"Successfully saved data to {output_file}")
        except Exception as e:
            logging.error(f"Failed to save data to Parquet file: {e}")
