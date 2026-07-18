import pandas as pd

# Load NASA data
df = pd.read_csv("data/fires_raw.csv")

# Function to calculate risk
def calculate_risk(row):

    score = 0

    if row["bright_ti4"] > 340:
        score += 50

    elif row["bright_ti4"] > 330:
        score += 30

    if row["frp"] > 10:
        score += 50

    elif row["frp"] > 5:
        score += 30

    return score

# Create risk score column
df["risk_score"] = df.apply(calculate_risk, axis=1)

# Create risk category
def classify(score):

    if score >= 70:
        return "HIGH"

    elif score >= 40:
        return "MEDIUM"

    else:
        return "LOW"

df["risk_level"] = df["risk_score"].apply(classify)

# Save processed data
df.to_csv("data/fires_processed.csv", index=False)

print("Processing Complete")