"""
Kafka Producer - Fetches live Bitcoin prices from CoinGecko API
and publishes them to a Kafka topic every 10 seconds.
"""

from kafka import KafkaProducer
import requests
import json
import time
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

url = "https://api.coingecko.com/api/v3/simple/price"

params = {
    'ids': 'bitcoin',
    'vs_currencies': 'usd'
}

print("Kafka Producer Started...")

while True:
    try:
        response = requests.get(url, params=params)
        data = response.json()

        price = data['bitcoin']['usd']

        message = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'price': price
        }

        producer.send('crypto_prices', value=message)

        print(f"Sent: {message}")

        time.sleep(10)

    except Exception as e:
        print("Error:", e)
