import requests
import pandas as pd
import time
from textblob import TextBlob

# 🔐 CONFIG
NEWS_API_KEY = "7cef16abbd3f4d5ea1d562117a7ff9f6"
BOT_TOKEN = "8327184356:AAFGyU3lQdCm7NbdNEDzkRrwmc6NXw6bb54"
CHAT_ID = "8194487348"

# 📈 Breakout Detection
def compute_rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def detect_breakout(df):
    ema_fast = df["Close"].ewm(span=10).mean()
    ema_slow = df["Close"].ewm(span=30).mean()
    rsi = compute_rsi(df["Close"])
    breakout = (ema_fast > ema_slow) & (rsi > 60)
    return breakout.iloc[-1]

# 📰 News + Sentiment
def analyze_sentiment(text):
    if not text:
        return "Neutral", 0.0
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "Positive", polarity
    elif polarity < -0.1:
        return "Negative", polarity
    else:
        return "Neutral", polarity

def fetch_nifty_news_with_sentiment():
    query = "Nifty 50 OR NSE OR Sensex"
    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()
    articles = data.get("articles", [])
    enriched = []
    for a in articles:
        sentiment, score = analyze_sentiment(a["description"])
        enriched.append({
            "title": a["title"],
            "source": a["source"]["name"],
            "published": a["publishedAt"],
            "description": a["description"],
            "url": a["url"],
            "sentiment": sentiment,
            "score": round(score, 2)
        })
    return pd.DataFrame(enriched)

# 📲 Telegram Alerts
def send_to_telegram(message, bot_token, chat_id):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    requests.post(url, data=payload)

def push_top_news_to_telegram(news_df, bot_token, chat_id, sentiment_filter="Positive"):
    top_news = news_df[(news_df["sentiment"] == sentiment_filter) & (news_df["score"] > 0.3)].head(3)
    for _, row in top_news.iterrows():
        msg = f"*{row['title']}*\n{row['description']}\n[Read more]({row['url']})"
        send_to_telegram(msg, bot_token, chat_id)

# 🔁 Main Loop
def handle_breakout_alert(df):
    if detect_breakout(df):
        news_df = fetch_nifty_news_with_sentiment()
        push_top_news_to_telegram(news_df, BOT_TOKEN, CHAT_ID)
        print("✅ Breakout detected! News pushed to Telegram.")
    else:
        print("⏳ No breakout. Monitoring...")

# 🧪 Example Usage
def get_latest_nifty_data():
    # Replace with your live data source (WebSocket, API, etc.)
    # For testing, load sample CSV or mock data
    return pd.read_csv("nifty_sample_data.csv")  # Ensure it has a 'Close' column

while True:
    df = get_latest_nifty_data()
    handle_breakout_alert(df)
    time.sleep(60)  # Check every minute