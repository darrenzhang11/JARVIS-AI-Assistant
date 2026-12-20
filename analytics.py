import pandas as pd
from pathlib import Path

# Locate the dataset
DATA_FILE = Path(__file__).parent / "sales_data.csv"

# Load business data
def load_data():
    df = pd.read_csv(DATA_FILE)
    df["Profit"] = df["Revenue"] - df["Expenses"]
    return df

# Calculate total revenue
def total_revenue():
    df = load_data()
    return df["Revenue"].sum()

# Calculate total profit
def total_profit():
    df = load_data()
    return df["Profit"].sum()

# Calculate profit margin
def profit_margin():
    return (total_profit() / total_revenue()) * 100

# Find the most profitable month
def best_month():
    df = load_data()
    best = df.loc[df["Profit"].idxmax()]
    return best["Month"]

# Generate a business performance report
def business_summary():
    return (
        f"Total revenue: ${total_revenue():,.2f}\n"
        f"Total profit: ${total_profit():,.2f}\n"
        f"Profit margin: {profit_margin():.2f}%\n"
        f"Most profitable month: {best_month()}"
    )

# Test the analytics system
if __name__ == "__main__":
    print("JARVIS Business Analytics Report")
    print("--------------------------------")
    print(business_summary())
