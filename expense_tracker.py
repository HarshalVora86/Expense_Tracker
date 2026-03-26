import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import seaborn as sns


class ExpenseTracker:

    def __init__(self, filepath='expenses.csv'):
        self.filepath = filepath
        self.df = self.load_data()

    def load_data(self):
        df = pd.read_csv(self.filepath)
        df['Date'] = pd.to_datetime(df['Date'])
        df["Amount"] = pd.to_numeric(df["Amount"])

        df.dropna(inplace=True)
        print(f"Data loaded: {len(df)} records.")
        return df

    def add_expense(self, date, amount, category, description):

        valid_categories = ["Food", "Transport", "Utilities", "Entertainment"]

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return

        if amount <= 0:
            print("Amount must be a positive number.")
            return

        valid = False
        for cat in valid_categories:
            if cat == category:
                valid = True
                break
        if not valid:
            print(f"Invalid category. Choose from: {valid_categories}")
            return

        new_row = {"Date": date, "Amount": amount,
                   "Category": category, "Description": description}

        self.df = pd.concat(
            [self.df, pd.DataFrame([new_row])], ignore_index=True)

        self.df["Date"] = pd.to_datetime(
            self.df["Date"]).dt.strftime("%Y-%m-%d")

        self.df.to_csv(self.filepath, index=False)
        print(f"Expense added: {category} - Rs.{amount} on {date}")

        self.df["Date"] = pd.to_datetime(self.df["Date"])

    def get_summary(self):
        amounts = np.array(self.df["Amount"])
        total = np.sum(amounts)

        print("\n--- Expense Summary ---")
        print(f"Total Expenses  : Rs.{total:.2f}")
        print(f"Mean Expense    : Rs.{np.mean(amounts):.2f}")
        print(f"Median Expense  : Rs.{np.median(amounts):.2f}")
        print(f"Min Expense     : Rs.{np.min(amounts):.2f}")
        print(f"Max Expense     : Rs.{np.max(amounts):.2f}")
        print(f"Total Records   : {len(amounts)}")

        print("\nCategory-wise Spending:")
        cat_total = self.df.groupby("Category")["Amount"].sum()
        for cat, amt in cat_total.items():
            percent = (amt / total) * 100
            print(f"  {cat} : Rs.{amt:.2f} ({percent:.1f}%)")

        print("\nMonthly Average Spending:")
        monthly = self.df.groupby(self.df["Date"].dt.to_period("M"))[
            "Amount"].mean()
        for month, avg in monthly.items():
            print(f"  {month} : Rs.{avg:.2f}")

    def filter_expenses(self, condition):

        filtered = self.df[self.df["Category"] == condition]

        if len(filtered) == 0:
            print("No records found.")
            return

        print(filtered)

    def generate_report(self):

        cat_totals = self.df.groupby("Category")["Amount"].sum()
        amounts = np.array(self.df["Amount"])

        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle("Smart Expense Tracker - Financial Report", fontsize=16)

        axes[0, 0].bar(cat_totals.index, cat_totals.values,
                       color="skyblue", edgecolor="black")
        axes[0, 0].set_title("Total Expenses by Category")
        axes[0, 0].set_xlabel("Category")
        axes[0, 0].set_ylabel("Amount (Rs.)")

        df_sorted = self.df.sort_values("Date")
        axes[0, 1].plot(df_sorted["Date"], df_sorted["Amount"],
                        marker="o", color="steelblue")
        axes[0, 1].set_title("Spending Trends Over Time")
        axes[0, 1].set_xlabel("Date")
        axes[0, 1].set_ylabel("Amount (Rs.)")

        axes[1, 0].pie(cat_totals.values,
                       labels=cat_totals.index, autopct="%1.1f%%")
        axes[1, 0].set_title("Spending Distribution by Category")

        sns.histplot(data=self.df, x="Amount", hue="Category",
                     bins=10, ax=axes[1, 1], palette="Set2")
        axes[1, 1].set_title("Expense Amount Distribution (Seaborn)")
        axes[1, 1].set_xlabel("Amount (Rs.)")
        axes[1, 1].set_ylabel("Frequency")

        plt.tight_layout()
        plt.savefig("expense_report.png")
        plt.show()


tracker = ExpenseTracker()

while True:
    print("="*25)
    print("1. Add expense")
    print("2. View summary")
    print("3. Filter expenses")
    print("4. Generate report")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            date = input("Enter date (YYYY-MM-DD): ")
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")
            tracker.add_expense(date, amount, category, description)

        case 2:
            tracker.get_summary()

        case 3:
            category = input("Enter category to filter: ")
            tracker.filter_expenses(condition=category)

        case 4:
            tracker.generate_report()

        case 5:
            print("Thank you for using smart expense tracker application")
            break

        case _:
            print("Invalid choice")
