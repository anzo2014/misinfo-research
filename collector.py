import praw
import pandas as pd
from datetime import datetime

# Reddit API credentials
reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="MisinfoResearch by u/YOUR_REDDIT_USERNAME"
)

# Subreddits to monitor
SUBREDDITS = [
    "politics", "news", "worldnews", 
    "PoliticalDiscussion", "conspiracy"
]

def collect_posts(subreddit_name, limit=100):
    """Collect top posts from a subreddit"""
    posts = []
    subreddit = reddit.subreddit(subreddit_name)
    
    for post in subreddit.hot(limit=limit):
        posts.append({
            "title": post.title,
            "text": post.selftext,
            "score": post.score,
            "comments": post.num_comments,
            "created": datetime.fromtimestamp(post.created_utc),
            "url": post.url,
            "subreddit": subreddit_name
        })
    
    return pd.DataFrame(posts)

def main():
    all_posts = []
    for sub in SUBREDDITS:
        print(f"Collecting from r/{sub}...")
        df = collect_posts(sub)
        all_posts.append(df)
    
    combined = pd.concat(all_posts, ignore_index=True)
    combined.to_csv("collected_posts.csv", index=False)
    print(f"Saved {len(combined)} posts to collected_posts.csv")

if __name__ == "__main__":
    main()
