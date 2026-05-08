import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import pickle

# Create a small dataset manually so you don't need the CSV file yet
data = pd.DataFrame({
    'Glucose': [85, 150, 110, 180, 90, 160, 120, 140],
    'BMI': [22, 30, 25, 35, 24, 32, 28, 33],
    'Age': [25, 45, 30, 50, 22, 40, 35, 48],
    'Outcome': [0, 1, 0, 1, 0, 1, 0, 1]
})

# Separate features (X) and result (y)
X = data.drop('Outcome', axis=1)
y = data['Outcome']

# Preprocess
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train the "Brain"
model = LogisticRegression()
model.fit(X_scaled, y)

# Save the Brain and the Scaler to a file
with open('diabetes_model.pkl', 'wb') as f:
    pickle.dump((model, scaler), f)

print("Success! 'diabetes_model.pkl' created using manual data.")