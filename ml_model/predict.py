import joblib
import pandas as pd

model = joblib.load("model.pkl")

# Example input
sample = pd.DataFrame([{
    "age": 55,
    "thalach": 140,
    "oldpeak": 2.3
}])

prediction = model.predict(sample)

print("Prediction:", prediction)