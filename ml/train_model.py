# ============================================
# Crop Yield Prediction - Train Model
# Module 7 (Part 1)
# ============================================

# Import Libraries
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# ============================================
# Step 1: Load Dataset
# ============================================

df = pd.read_csv("crop_yield_cleaned.csv")

print("Dataset Loaded Successfully!\n")

print(df.head())

print("\nColumns:")
print(df.columns)

print("\nDataset Shape:")
print(df.shape)

# ============================================
# Step 2: Encode Categorical Columns
# ============================================

crop_encoder = LabelEncoder()
season_encoder = LabelEncoder()
state_encoder = LabelEncoder()

df["Crop"] = crop_encoder.fit_transform(df["Crop"])
df["Season"] = season_encoder.fit_transform(df["Season"])
df["State"] = state_encoder.fit_transform(df["State"])

print("\nEncoding Completed Successfully!\n")
print(df.head())

# ============================================
# Step 3: Feature Selection
# ============================================

X = df.drop("Yield", axis=1)
y = df["Yield"]

print("\nFeatures (X):")
print(X.head())

print("\nTarget (y):")
print(y.head())

# ============================================
# Step 4: Train-Test Split
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTrain-Test Split Completed Successfully!\n")

print("Training Features :", X_train.shape)
print("Testing Features  :", X_test.shape)
print("Training Target   :", y_train.shape)
print("Testing Target    :", y_test.shape)

from sklearn.ensemble import RandomForestRegressor

# Create the model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print("\nRandom Forest Model Trained Successfully!")
# ============================================
# Step 6: Evaluate the Model
# ============================================

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
import numpy as np

# Make predictions
y_pred = model.predict(X_test)

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n===== Model Performance =====")

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
print(f"R² Score: {r2:.4f}")
# ============================================
# Step 7: Save Model and Encoders
# ============================================

import joblib

# Save the trained model
joblib.dump(model, "crop_yield_model.pkl")

# Save the encoders
joblib.dump(crop_encoder, "crop_encoder.pkl")
joblib.dump(season_encoder, "season_encoder.pkl")
joblib.dump(state_encoder, "state_encoder.pkl")

print("\nModel and Encoders Saved Successfully!")