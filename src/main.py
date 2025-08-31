import logging
import pandas as pd
from datetime import datetime
from collector.scraper import TweetScraper
from processor.data_cleaner import DataCleaner
from processor.data_storage import DataStorage
from analyzer.text_to_signal import SignalGenerator

def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("Starting the full market intelligence data pipeline.")

    # 1. Data Collection
    scraper = TweetScraper(target_tweets=2000)
    raw_tweets_df = scraper.scrape()

    if raw_tweets_df.empty:
        logging.error("Failed to collect any tweets. Exiting.")
        return

    # 2. Data Processing & Storage
    cleaner = DataCleaner()
    cleaned_df = cleaner.clean(raw_tweets_df)

    storage = DataStorage()
    timestamp_filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    storage.save_to_parquet(cleaned_df, timestamp_filename)

    # 3. Analysis & Insights
    signal_generator = SignalGenerator()
    final_df = signal_generator.generate_signals(cleaned_df)

    # Save a sample of the output data and analysis results
    output_filename = f"data/analysis_results_{timestamp_filename}.csv"
    final_df[['timestamp', 'username', 'content', 'sentiment_score', 'composite_signal', 'signal_confidence']].to_csv(output_filename, index=False)
    logging.info(f"Sample analysis results saved to {output_filename}")

    logging.info("Pipeline completed successfully.")

if __name__ == "__main__":
    main()
