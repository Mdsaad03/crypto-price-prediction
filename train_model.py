"""
LSTM Model Training - Loads collected crypto price data from CSV,
creates sequences, trains a 3-layer LSTM network, and saves the
model and scaler for later prediction.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
import joblib

# Load Data
file_path = "data/crypto_prices.csv"

df = pd.read_csv(file_path)

# Keep only price column
prices = df['price'].values.reshape(-1, 1)

# Scale data
scaler = MinMaxScaler(feature_range=(0, 1))
scaled_data = scaler.fit_transform(prices)

# Save scaler
joblib.dump(scaler, 'models/scaler.save')

# Sequence Creation
sequence_length = 20

X = []
y = []

for i in range(sequence_length, len(scaled_data)):
    X.append(scaled_data[i - sequence_length:i])
    y.append(scaled_data[i])

X = np.array(X)
y = np.array(y)

# Build LSTM Model
model = Sequential()

model.add(LSTM(128, return_sequences=True, input_shape=(X.shape[1], 1)))
model.add(Dropout(0.3))

model.add(LSTM(64, return_sequences=True))
model.add(Dropout(0.3))

model.add(LSTM(32))
model.add(Dropout(0.3))

model.add(Dense(1))

model.compile(
    optimizer='adam',
    loss='mean_squared_error'
)

# Train
early_stop = EarlyStopping(
    monitor='loss',
    patience=5
)

model.fit(
    X,
    y,
    epochs=50,
    batch_size=32,
    callbacks=[early_stop]
)

# Save model
model.save('models/lstm_model.h5')

print("Model Training Completed")
