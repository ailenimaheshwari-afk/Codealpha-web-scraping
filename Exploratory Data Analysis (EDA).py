import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

print("First 5 Rows")
print(df.head())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistics")
print(df.describe())

print("\nCorrelation")
print(df.select_dtypes(include='number').corr())

sns.pairplot(df)
plt.show()
