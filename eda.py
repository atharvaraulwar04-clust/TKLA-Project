import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = pd.read_csv('machine_data.csv')

print(data.head())
print(data.describe())

sns.heatmap(data.corr(), annot=True)
plt.show()

sns.countplot(x='Failure', data=data)
plt.show()