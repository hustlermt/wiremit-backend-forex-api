# C:\xampp01\htdocs\Websites\chatbot-admin\dashboard\utils.py
import requests
from decimal import Decimal
import os
# Assuming you've stored your API keys as environment variables
# FIXER_IO_KEY = "c4195425916863a86cf6ed01a14ab119"
# EXCHANGERATES_DATA_KEY = "WWvv0Qe4saMijOLKDnVZ0ziXlczhCisX"
FIXER_IO_KEY = os.getenv("FIXER_IO_KEY")
EXCHANGERATES_DATA_KEY = os.getenv("EXCHANGERATES_DATA_KEY")

def fetch_forex_rates():
    collected_rates = {"GBP": [], "ZAR": []}

    # API 1: Open Exchange Rates
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        res = requests.get(url, timeout=5)
        res.raise_for_status() 
        data = res.json()
        if "rates" in data:
            rates = data["rates"]
            for currency in ["GBP", "ZAR"]:
                if currency in rates:
                    collected_rates[currency].append(Decimal(str(rates[currency])))
    except Exception as e:
        print(f"Error fetching from Open ER API: {e}")

    # API 2: Fixer.io
    try:
        url = f"http://data.fixer.io/api/latest?access_key={FIXER_IO_KEY}&base=USD"
        res = requests.get(url, timeout=5)
        res.raise_for_status()
        data = res.json()
        if "rates" in data:
            rates = data["rates"]
            for currency in ["GBP", "ZAR"]:
                if currency in rates:
                    collected_rates[currency].append(Decimal(str(rates[currency])))
    except Exception as e:
        print(f"Error fetching from Fixer.io: {e}")

    # API 3: Exchangerates Data API
    try:
        url = "https://api.apilayer.com/exchangerates_data/latest?base=USD"
        headers = {"apikey": EXCHANGERATES_DATA_KEY}
        res = requests.get(url, headers=headers, timeout=5)
        res.raise_for_status()
        data = res.json()
        if "rates" in data:
            rates = data["rates"]
            for currency in ["GBP", "ZAR"]:
                if currency in rates:
                    collected_rates[currency].append(Decimal(str(rates[currency])))
    except Exception as e:
        print(f"Error fetching from Exchangerates Data API: {e}")

    averaged = {}
    for currency, values in collected_rates.items():
        if values:
            avg = sum(values) / Decimal(str(len(values)))
            avg += Decimal("0.10")
            averaged[f"USD-{currency}"] = round(avg, 4)

    if "USD-GBP" in averaged and "USD-ZAR" in averaged:
        zar_gbp_rate = averaged["USD-GBP"] / averaged["USD-ZAR"]
        zar_gbp_rate += Decimal("0.10") 
        averaged["ZAR-GBP"] = round(zar_gbp_rate, 4)
    
    return averaged