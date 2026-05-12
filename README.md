# Real-Time Cryptocurrency Price Prediction System

A real-time Bitcoin price prediction system using **Apache Kafka**, **Apache Spark Structured Streaming**, and **LSTM** deep learning.

## Architecture

```
CoinGecko API → Kafka Producer → Kafka Topic → Spark Structured Streaming → CSV Storage → LSTM Model → Future Price Prediction → Visualization Dashboard
```

## Project Structure

```
crypto-price-prediction/
├── producer.py            # Kafka producer (CoinGecko → Kafka)
├── spark_streaming.py     # Spark consumer (Kafka → CSV)
├── train_model.py         # LSTM model training
├── predict.py             # Real-time price prediction
├── dashboard.py           # Matplotlib visualization dashboard
├── requirements.txt       # Python dependencies
├── models/                # Saved LSTM model & scaler
├── data/                  # CSV price data & predictions
└── checkpoints/           # Spark streaming checkpoints
```

## Prerequisites

- **Python 3.8+**
- **Apache Kafka** (with Zookeeper)
- **Apache Spark** (3.x recommended)
- **Java 8 or 11** (required by Kafka & Spark)

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

### 1. Start Kafka

Terminal 1 — Start Zookeeper:
```bash
zookeeper-server-start.bat config/zookeeper.properties
```

Terminal 2 — Start Kafka Broker:
```bash
kafka-server-start.bat config/server.properties
```

### 2. Create Kafka Topic

```bash
kafka-topics.bat --create --topic crypto_prices --bootstrap-server localhost:9092
```

### 3. Start the Kafka Producer

```bash
python producer.py
```

Fetches live Bitcoin prices from CoinGecko every 10 seconds and publishes to the `crypto_prices` Kafka topic.

### 4. Start Spark Structured Streaming

```bash
spark-submit spark_streaming.py
```

Consumes from Kafka, parses JSON, and writes to `data/crypto_prices/` as CSV.

### 5. Train the LSTM Model

After collecting sufficient data:
```bash
python train_model.py
```

Trains a 3-layer LSTM network (128 → 64 → 32 units) with dropout regularization.

### 6. Predict Future Prices

```bash
python predict.py
```

Uses the last 20 price points to predict the next Bitcoin price.

### 7. Run the Dashboard

```bash
python dashboard.py
```

Live-updating matplotlib chart with Bitcoin price, MA20, and MA50 indicators.

## Key Technologies

| Technology | Purpose |
|---|---|
| **Apache Kafka** | Real-time message streaming |
| **Apache Spark** | Structured streaming processing |
| **TensorFlow/Keras** | LSTM deep learning model |
| **MinMaxScaler** | Data normalization (0–1) |
| **Matplotlib** | Animated price visualization |
| **CoinGecko API** | Live cryptocurrency prices |

## LSTM Model Architecture

| Layer | Units | Dropout |
|---|---|---|
| LSTM 1 | 128 | 0.3 |
| LSTM 2 | 64 | 0.3 |
| LSTM 3 | 32 | 0.3 |
| Dense | 1 | — |

- **Optimizer:** Adam
- **Loss:** Mean Squared Error
- **Early Stopping:** patience=5

## License

MIT
