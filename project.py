import tkinter as tk
from tkinter import messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["health_tracker"]
collection = db["records"]

root = tk.Tk()
root.title("Health Tracker")
root.geometry("400x400")

tk.Label(root, text="Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(root)
date_entry.pack()

tk.Label(root, text="Steps").pack()
steps_entry = tk.Entry(root)
steps_entry.pack()

tk.Label(root, text="Calories Burned").pack()
cal_entry = tk.Entry(root)
cal_entry.pack()

def add_data():
    date = date_entry.get()
    steps = steps_entry.get()
    calories = cal_entry.get()

    if date == "" or steps == "" or calories == "":
        messagebox.showerror("Error", "All fields required")
        return

    data = {
        "date": date,
        "steps": int(steps),
        "calories": int(calories)
    }

    collection.insert_one(data)
    messagebox.showinfo("Success", "Data Added")

def view_data():
    data = list(collection.find({}, {"_id": 0}))
    if not data:
        messagebox.showinfo("Info", "No data found")
        return

    df = pd.DataFrame(data)
    messagebox.showinfo("Data", df.to_string())

def show_analysis():
    data = list(collection.find({}, {"_id": 0}))
    if not data:
        messagebox.showinfo("Info", "No data to analyze")
        return

    df = pd.DataFrame(data)

    avg_steps = np.mean(df["steps"])
    avg_cal = np.mean(df["calories"])

    messagebox.showinfo("Analysis",
        f"Average Steps: {avg_steps}\nAverage Calories: {avg_cal}")

def plot_graph():
    data = list(collection.find({}, {"_id": 0}))
    if not data:
        messagebox.showinfo("Info", "No data to plot")
        return

    df = pd.DataFrame(data)

    plt.figure()
    plt.plot(df["date"], df["steps"], marker='o')
    plt.title("Steps per Day")
    plt.xlabel("Date")
    plt.ylabel("Steps")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Buttons
tk.Button(root, text="Add Data", command=add_data).pack(pady=5)
tk.Button(root, text="View Data", command=view_data).pack(pady=5)
tk.Button(root, text="Show Analysis", command=show_analysis).pack(pady=5)
tk.Button(root, text="Plot Graph", command=plot_graph).pack(pady=5)

root.mainloop()