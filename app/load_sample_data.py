import json
from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg2://postgres:khizarhayyata007@localhost:5432/makeup_db"

engine = create_engine(DATABASE_URL)

with open("app/sample_tweets.json", "r", encoding="utf-8") as f:
    tweets = json.load(f)

insert_query = text("""
    INSERT INTO makeup_tweets (
        tweet_id, username, text, keyword, like_count, retweet_count,
        reply_count, quote_count, lang, hashtags, brand_mentioned, created_at
    )
    VALUES (
        :tweet_id, :username, :text, :keyword, :like_count, :retweet_count,
        :reply_count, :quote_count, :lang, :hashtags, :brand_mentioned, :created_at
    )
    ON CONFLICT (tweet_id) DO NOTHING
""")

with engine.begin() as conn:
    for tweet in tweets:
        conn.execute(insert_query, tweet)

print("Sample data inserted successfully.")