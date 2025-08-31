import snscrape.modules.twitter as sntwitter
import pandas as pd
import logging
import time
import random
from datetime import datetime, timedelta

class TweetScraper:
    def __init__(self, target_tweets=2000):
        self.target_tweets = target_tweets
        self.hashtags = ["#nifty50", "#sensex", "#intraday", "#banknifty"]
        self.tweets_list = []
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    def scrape(self):
        logging.info("Starting tweet scraping process.")

        start_time = datetime.now() - timedelta(hours=24)
        query = " OR ".join(self.hashtags) + f" since:{start_time.strftime('%Y-%m-%d')} until:{datetime.now().strftime('%Y-%m-%d')}"

        try:
            for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
                if len(self.tweets_list) >= self.target_tweets:
                    logging.info(f"Target of {self.target_tweets} tweets reached. Stopping.")
                    break

                # Check if tweet is from the last 24 hours
                if tweet.date < start_time:
                    continue

                self.tweets_list.append({
                    "username": tweet.user.username,
                    "timestamp": tweet.date,
                    "content": tweet.content,
                    "retweets": tweet.retweetCount,
                    "likes": tweet.likeCount,
                    "replies": tweet.replyCount,
                    "mentions": [mention.username for mention in tweet.mentionedUsers] if tweet.mentionedUsers else [],
                    "hashtags": tweet.hashtags,
                })

                if (i + 1) % 100 == 0:
                    logging.info(f"Scraped {len(self.tweets_list)} tweets so far.")

                # Introduce random delays to mimic human behavior and avoid rate limiting
                time.sleep(random.uniform(1, 5))

        except Exception as e:
            logging.error(f"An error occurred during scraping: {e}")

        logging.info(f"Scraping completed. Total tweets collected: {len(self.tweets_list)}")
        return pd.DataFrame(self.tweets_list)
