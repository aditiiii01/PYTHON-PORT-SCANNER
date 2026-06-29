import pandas as pd
import os

FILE = "expenses.csv"

def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    else:
        df = pd.DataFrame(columns=["Date","Category","Amount","Description"])
        df.to_csv(FILE, index=False)
        return df

def save_data(df):
    try:
        df.to_csv(FILE, index=False)
    except Exception as e:
        print("Error saving:", e)

def add_expense(date, category, amount, desc):
    df = load_data()
    new_row = pd.DataFrame([[date, category, amount, desc]],
                           columns=df.columns)
    df = pd.concat([df, new_row], ignore_index=True)
    save_data(df)