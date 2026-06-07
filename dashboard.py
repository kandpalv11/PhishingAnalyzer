import pandas as pd
import matplotlib.pyplot as plt
import os
from config import CSV_FILE

def show_dashboard():

    if not os.path.exists(CSV_FILE):
        print("No reports available.")
        return

    df = pd.read_csv(CSV_FILE)

    counts = df["Risk"].value_counts()

    plt.figure(figsize=(8,5))
    counts.plot(kind="bar")

    plt.title("Phishing Email Dashboard")
    plt.xlabel("Risk Level")
    plt.ylabel("Emails")

    plt.tight_layout()
    plt.show()