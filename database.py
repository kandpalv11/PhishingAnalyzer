import pandas as pd
import os
from datetime import datetime
from config import CSV_FILE

def save_report(score, urls, risk):

    report = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Score": score,
        "URLs": urls,
        "Risk": risk
    }

    df = pd.DataFrame([report])

    if os.path.exists(CSV_FILE):
        df.to_csv(
            CSV_FILE,
            mode="a",
            header=False,
            index=False
        )
    else:
        df.to_csv(
            CSV_FILE,
            index=False
        )