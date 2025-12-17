import pandas as pd

# Load dataset
df = pd.read_csv("data/hr_attrition.csv")

# Attrition rate
attrition_rate = (df["Attrition"] == "Yes").mean() * 100
print(f"Attrition Rate: {attrition_rate:.2f}%")

# Average tenure by attrition
print("\nAverage Years at Company:")
print(df.groupby("Attrition")["YearsAtCompany"].mean())

# Income comparison
print("\nAverage Monthly Income:")
print(df.groupby("Attrition")["MonthlyIncome"].mean())

# Overtime impact
print("\nOvertime vs Attrition:")
print(pd.crosstab(df["OverTime"], df["Attrition"]))
