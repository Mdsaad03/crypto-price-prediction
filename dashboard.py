"""
Visualization Dashboard - Animated matplotlib chart that refreshes
every 15 seconds, plotting real-time Bitcoin prices with MA20 and
MA50 moving average overlays.
"""

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('ggplot')

fig, ax = plt.subplots(figsize=(12, 6))


def animate(i):
    try:
        df = pd.read_csv('data/crypto_prices.csv')

        df['timestamp'] = pd.to_datetime(df['timestamp'])

        ax.clear()

        ax.plot(df['timestamp'], df['price'], label='Bitcoin Price')

        # Moving averages
        df['MA20'] = df['price'].rolling(20).mean()
        df['MA50'] = df['price'].rolling(50).mean()

        ax.plot(df['timestamp'], df['MA20'], label='MA20')
        ax.plot(df['timestamp'], df['MA50'], label='MA50')

        ax.set_title('Real-Time Bitcoin Price Analysis')
        ax.set_xlabel('Time')
        ax.set_ylabel('Price (USD)')

        ax.legend()

    except Exception as e:
        print(e)


ani = FuncAnimation(fig, animate, interval=15000)

plt.tight_layout()
plt.show()
