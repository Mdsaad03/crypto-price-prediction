"""
Real-Time Prediction - Loads the trained LSTM model and scaler,
reads the latest price data, and predicts the next future price.
Appends predictions to predictions.csv.
"""

import pandas as pd
import numpy as np
from tensorflow.keras.models import load_model
import joblib
from datetime import datetime

# Load model and scaler
model = load_model('models/lstm_model.h5')
scaler = joblib.load('models/scaler.save')

# Load latest data
file_path = 'data/crypto_prices.csv'
df = pd.read_csv(file_path)

# Get latest prices
prices = df['price'].values.reshape(-1, 1)

# Scale
scaled_prices = scaler.transform(prices)

# Get last 20 values
sequence = scaled_prices[-20:]

X_test = np.array([sequence])

# Predict
prediction_scaled = model.predict(X_test)

# Inverse scale
prediction = scaler.inverse_transform(prediction_scaled)

future_price = prediction[0][0]

print(f"Predicted Future Price: ${future_price:.2f}")

# Save prediction
prediction_df = pd.DataFrame({
    'timestamp': [datetime.now()],
    'predicted_price': [future_price]
})

prediction_df.to_csv(
    'data/predictions.csv',
    mode='a',
    header=False,
    index=False
)
