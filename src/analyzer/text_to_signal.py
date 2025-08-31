import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import logging

class SignalGenerator:
    def __init__(self):
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        self.tfidf_vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    def generate_signals(self, df):
        if df.empty:
            logging.warning("DataFrame is empty. Cannot generate signals.")
            return df

        logging.info("Generating quantitative signals from text data.")

        # 1. Text-to-Signal Conversion (TF-IDF)
        tfidf_matrix = self.tfidf_vectorizer.fit_transform(df['cleaned_content'])
        feature_names = self.tfidf_vectorizer.get_feature_names_out()
        tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)
        df = pd.concat([df.reset_index(drop=True), tfidf_df], axis=1)

        # 2. Sentiment Analysis (VADER)
        df['sentiment_compound'] = df['cleaned_content'].apply(
            lambda x: self.sentiment_analyzer.polarity_scores(x)['compound']
        )
        df['sentiment_score'] = df['sentiment_compound'].apply(self._classify_sentiment)

        # 3. Signal Aggregation
        df['engagement_signal'] = df['retweets'] + df['likes'] + df['replies']
        df['composite_signal'] = df['sentiment_compound'] * (
            1 + (df['engagement_signal'] / df['engagement_signal'].max())
        )
        df['signal_confidence'] = df['engagement_signal'] / df['engagement_signal'].max()

        logging.info("Signal generation complete.")
        return df

    def _classify_sentiment(self, score):
        if score >= 0.05:
            return "positive"
        elif score <= -0.05:
            return "negative"
        else:
            return "neutral"
