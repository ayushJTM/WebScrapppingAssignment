import pandas as pd
import re
import logging

class DataCleaner:
    def __init__(self):
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    def clean(self, df):
        logging.info("Starting data cleaning and normalization.")

        if df.empty:
            logging.warning("Input DataFrame is empty. No cleaning to perform.")
            return df

        # Deduplication
        initial_count = len(df)
        df.drop_duplicates(subset=["content", "username"], inplace=True)
        logging.info(f"Removed {initial_count - len(df)} duplicate tweets.")

        # Handle Unicode and special characters
        # This function handles the removal of common non-text characters and normalization
        def normalize_text(text):
            text = str(text)  # Ensure content is string
            text = text.encode('ascii', 'ignore').decode('ascii')  # Remove non-ASCII characters
            text = text.lower()  # Convert to lowercase
            text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)  # Remove URLs
            text = re.sub(r'\@\w+|\#', '', text)  # Remove mentions and hashtags
            return text.strip()

        df['cleaned_content'] = df['content'].apply(normalize_text)

        logging.info("Data cleaning and normalization complete.")
        return df
