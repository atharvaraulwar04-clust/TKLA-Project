import pandas as pd
import numpy as np

np.random.seed(42)

rows = 5000

temperature = np.random.normal(70, 10, rows)
vibration = np.random.normal(0.5, 0.2, rows)
pressure = np.random.normal(120, 15, rows)
motor_current = np.random.normal(18, 5, rows)
runtime_hours = np.random.randint(100, 5000, rows)
alarm = np.random.randint(0, 2, rows)

failure = []

for i in range(rows):
    if (
        temperature[i] > 85 or
        vibration[i] > 1.0 or
        motor_current[i] > 25
    ):
        failure.append(1)
    else:
        failure.append(0)

machine_data = pd.DataFrame({
    'Temperature': temperature,
    'Vibration': vibration,
    'Pressure': pressure,
    'Motor_Current': motor_current,
    'Runtime_Hours': runtime_hours,
    'Alarm': alarm,
    'Failure': failure
})

machine_data.to_csv('machine_data.csv', index=False)

print("Dataset Generated Successfully")