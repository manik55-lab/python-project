import pandas as pd
import numpy as np
import os

class HealthTracker:
    def __init__(self, file_name="health_data.csv"):
        self.file_name = file_name
        self.df = self.load_data()

    # -------- Load Data --------
    def load_data(self):
        if os.path.exists(self.file_name):
            return pd.read_csv(self.file_name)
        else:
            return pd.DataFrame(columns=["date", "steps", "calories"])

    # -------- Save Data --------
    def save_data(self):
        self.df.to_csv(self.file_name, index=False)

    # -------- Add Data --------
    def add_data(self):
        date = input("Enter Date (YYYY-MM-DD): ")

        if date.strip() == "":
            print("❌ Error: Date required")
            return

        try:
            steps = input("Enter Steps: ").replace(",", "").strip()
            calories = input("Enter Calories Burned: ").replace(",", "").strip()

            steps = int(steps)
            calories = int(calories)

            if steps < 0 or calories < 0:
                print("❌ Values must be positive")
                return

        except ValueError:
            print("❌ Error: Please enter valid numeric values")
            return

        new_row = pd.DataFrame({
            "date": [date],
            "steps": [steps],
            "calories": [calories]
        })

        self.df = pd.concat([self.df, new_row], ignore_index=True)
        self.save_data()

        print("✅ Data Added Successfully")

    # -------- View Data --------
    def view_data(self):
        if self.df.empty:
            print("⚠️ No data found")
            return

        print("\n📊 Stored Data:\n")
        print(self.df.to_string(index=False))

    # -------- Analysis --------
    def show_analysis(self):
        if self.df.empty:
            print("⚠️ No data to analyze")
            return

        avg_steps = np.mean(self.df["steps"])
        avg_cal = np.mean(self.df["calories"])

        print("\n📈 Analysis:")
        print(f"Average Steps: {avg_steps:.2f}")
        print(f"Average Calories: {avg_cal:.2f}")

    # -------- Text Graph --------
    def show_text_graph(self):
        if self.df.empty:
            print("⚠️ No data to display graph")
            return

        print("\n📊 Steps Graph (Text Based):\n")
        for i in range(len(self.df)):
            bars = "*" * (self.df["steps"][i] // 1000)
            print(f"{self.df['date'][i]} | {bars} ({self.df['steps'][i]})")


# -------- Main Program --------

def main():
    tracker = HealthTracker()

    while True:
        print("\n====== Health Tracker ======")
        print("1. Add Data")
        print("2. View Data")
        print("3. Show Analysis")
        print("4. Show Text Graph")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.add_data()
        elif choice == "2":
            tracker.view_data()
        elif choice == "3":
            tracker.show_analysis()
        elif choice == "4":
            tracker.show_text_graph()
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")


# Run Program
if __name__ == "__main__":
    main()