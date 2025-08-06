# 📈 Nifty 50 Breakout Alert System with News Sentiment

This project detects real-time breakout signals on the Nifty 50 index using technical indicators (EMA crossover + RSI), analyzes recent financial news sentiment, and sends actionable alerts to Telegram.

---

## 🚀 Features

- ✅ Real-time breakout detection using EMA and RSI
- 📰 Fetches latest Nifty 50 news using NewsAPI
- 💬 Analyzes sentiment using TextBlob
- 📲 Sends top positive headlines to Telegram on breakout
- 🔁 Runs in a loop for continuous monitoring

---

## 🧱 Tech Stack

- Python 3.8+
- Pandas
- TextBlob (for sentiment analysis)
- NewsAPI.org (for news data)
- Telegram Bot API

---

## 🔧 Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/nifty-breakout-alert.git
cd nifty-breakout-alert