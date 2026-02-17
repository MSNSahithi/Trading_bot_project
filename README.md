# 🚀 Binance Futures Trading Bot

A Python-based command line trading bot for Binance Futures.  
This bot allows users to place MARKET and LIMIT orders with automatic minimum notional calculation to avoid Binance order size errors.

---

## 🔥 Features

- ✅ Binance Futures Trading Support
- ✅ MARKET & LIMIT Orders
- ✅ Automatic Minimum Notional Calculation ($100+)
- ✅ Secure API Key Handling using `.env`
- ✅ Structured Logging System
- ✅ Input Validation
- ✅ Modular Project Structure

---

## 🛠 Tech Stack

- Python 3
- Binance API
- Click (CLI Framework)
- python-dotenv
- Logging Module

---

## 📂 Project Structure

trading_bot/
│
├── bot/
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ └── logging_config.py
│
├── cli.py
├── .env
└── README.md


---

## 🔐 Setup Instructions

### 1️⃣ Clone the Repository

git clone https://github.com/yourusername/trading-bot.git

cd trading-bot

---

### 2️⃣ Create Virtual Environment

python -m venv venv


Activate environment:

**Windows**

venv\Scripts\activate


---

### 3️⃣ Install Dependencies

pip install -r requirements.txt


---

### 4️⃣ Create .env File

Create a `.env` file in the root folder:

BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_secret_key_here


⚠️ Never share your API keys publicly.  
⚠️ Do NOT enable withdrawals in API settings.

---

## 🚀 Usage

### ▶ Place MARKET Order

python cli.py --symbol BTCUSDT --side BUY --order_type MARKET


### ▶ Place LIMIT Order

python cli.py --symbol BTCUSDT --side BUY --order_type LIMIT --price 50000


---

## 🧠 How It Works

- Fetches live mark price from Binance
- Calculates safe quantity above Binance minimum notional requirement
- Places order using Binance Futures API
- Logs order request and response

---

## ⚠️ Important Notes

- Use Binance Testnet for practice
- Ensure Futures trading permission is enabled
- Keep API keys secure
- Trading involves risk

---

## 📈 Future Improvements

- Risk-based position sizing
- Stop Loss & Take Profit automation
- Leverage configuration
- Strategy integration (RSI, EMA, MACD)
- Web dashboard UI

---

## 📜 Disclaimer

This project is for educational purposes only.  
Cryptocurrency trading involves financial risk. Use responsibly.

