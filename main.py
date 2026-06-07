import tkinter as tk
from tkinter import messagebox

from analyzer import analyze_email
from database import save_report
from dashboard import show_dashboard

def run_analysis():

    email_text = text_box.get(
        "1.0",
        tk.END
    )

    if not email_text.strip():

        messagebox.showwarning(
            "Warning",
            "Please enter email content."
        )
        return

    result = analyze_email(email_text)

    result_label.config(
        text=
        f"Risk Score: {result['score']}\n\n"
        f"URLs Found: {result['urls']}\n\n"
        f"Keywords Found: {', '.join(result['keywords'])}\n\n"
        f"Status: {result['risk']}"
    )

    save_report(
        result["score"],
        result["urls"],
        result["risk"]
    )

def clear_text():

    text_box.delete(
        "1.0",
        tk.END
    )

    result_label.config(
        text="Analysis result will appear here."
    )

root = tk.Tk()

root.title(
    "AI Based Phishing Email Detection System"
)

root.geometry("900x650")

title = tk.Label(
    root,
    text="AI Based Phishing Email Detection System",
    font=("Arial",20,"bold")
)

title.pack(pady=10)

text_box = tk.Text(
    root,
    width=100,
    height=18
)

text_box.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(
    frame,
    text="Analyze Email",
    width=20,
    command=run_analysis
).grid(row=0,column=0,padx=10)

tk.Button(
    frame,
    text="Dashboard",
    width=20,
    command=show_dashboard
).grid(row=0,column=1,padx=10)

tk.Button(
    frame,
    text="Clear",
    width=20,
    command=clear_text
).grid(row=0,column=2,padx=10)

result_label = tk.Label(
    root,
    text="Analysis result will appear here.",
    justify="left",
    font=("Arial",12)
)

result_label.pack(
    pady=20
)

root.mainloop()