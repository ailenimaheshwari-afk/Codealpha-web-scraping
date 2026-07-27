import seaborn as sns
import pandas as pd

# Load dataset
tips = sns.load_dataset("tips")

# Average total bill by day
avg_bill = tips.groupby("day")["total_bill"].mean()

# Average tip by gender
avg_tip = tips.groupby("sex")["tip"].mean()

# Maximum and minimum total bill
max_bill = tips["total_bill"].max()
min_bill = tips["total_bill"].min()

# Print results
print("Average Total Bill by Day:")
print(avg_bill)

print("\nAverage Tip by Gender:")
print(avg_tip)

print("\nMaximum Total Bill:", max_bill)
print("Minimum Total Bill:", min_bill)
