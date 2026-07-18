import pandas as pd

df = pd.read_csv("data/fires_processed.csv")

print(df.head())

print("\nRisk Columns:")
print(df[["risk_score", "risk_level"]].head())