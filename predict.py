import joblib
import numpy as np

model = joblib.load('predictive_model.pkl')


def predict_failure(temp, vibration, pressure, current, runtime, alarm):

    data = np.array([[temp, vibration, pressure, current, runtime, alarm]])

    prediction = model.predict(data)

    probability = model.predict_proba(data)

    return prediction[0], probability.max()


result, confidence = predict_failure(
    92,
    1.3,
    145,
    28,
    4500,
    1
)

print("Prediction:", result)
print("Confidence:", confidence)