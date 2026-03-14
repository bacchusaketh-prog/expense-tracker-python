import pandas as pd
import csv
from datetime import datetime
from data import get_amount, get_category, get_date, get_description
import matplotlib.pyplot as plt


class FinanceCSV:
    DATA_FILE = "expense.csv" 
    FIELDS = ["date", "amount", "category", "description"]
    DATE_FORMAT = "%d-%m-%Y"

    @classmethod
    def initialize_file(cls):
        try:
            pd.read_csv(cls.DATA_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.FIELDS)
            df.to_csv(cls.DATA_FILE, index=False)

    @classmethod
    def add_transaction(cls, date, amount, category, description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description,
        }

        with open(cls.DATA_FILE, "a", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.FIELDS)
            writer.writerow(new_entry)

        print("Transaction added successfully!")

    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.DATA_FILE)

        df["date"] = pd.to_datetime(df["date"], format=cls.DATE_FORMAT)

        start_date = datetime.strptime(start_date, cls.DATE_FORMAT)
        end_date = datetime.strptime(end_date, cls.DATE_FORMAT)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]

        if filtered_df.empty:
            print("No transactions found in the selected date range.")
        else:
            print(
                f"\nTransactions from {start_date.strftime(cls.DATE_FORMAT)} "
                f"to {end_date.strftime(cls.DATE_FORMAT)}"
            )

            print(
                filtered_df.to_string(
                    index=False,
                    formatters={"date": lambda x: x.strftime(cls.DATE_FORMAT)}
                )
            )

            total_income = filtered_df[filtered_df["category"] == "Income"]["amount"].sum()
            total_expense = filtered_df[filtered_df["category"] == "Expense"]["amount"].sum()

            print("\nSummary")
            print(f"Total Income: ₹{total_income:.2f}")
            print(f"Total Expense: ₹{total_expense:.2f}")
            print(f"Net Savings: ₹{(total_income - total_expense):.2f}")

        return filtered_df


def add_transaction():
    FinanceCSV.initialize_file()

    date = get_date(
        "Enter transaction date (dd-mm-yyyy) or press Enter for today's date: ",
        allow_default=True,
    )

    amount = get_amount()
    category = get_category()
    description = get_description()

    FinanceCSV.add_transaction(date, amount, category, description)


def plot_transactions(df):
    df["date"] = pd.to_datetime(df["date"])
    df.set_index("date", inplace=True)

    income_df = df[df["category"] == "Income"].resample("D")["amount"].sum()
    expense_df = df[df["category"] == "Expense"].resample("D")["amount"].sum()

    plt.figure(figsize=(10, 5))

    plt.plot(income_df.index, income_df, label="Income", color="green")
    plt.plot(expense_df.index, expense_df, label="Expense", color="red")

    plt.xlabel("Date")
    plt.ylabel("Amount (₹)")
    plt.title("Income vs Expenses Over Time")

    plt.legend()
    plt.grid(True)
    plt.show()


def main():
    while True:
        print("\nFinance Tracker")
        print("1. Add new transaction")
        print("2. View transactions within date range")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            start_date = get_date("Enter start date (dd-mm-yyyy): ")
            end_date = get_date("Enter end date (dd-mm-yyyy): ")

            df = FinanceCSV.get_transactions(start_date, end_date)

            if not df.empty and input("Show graph? (y/n): ").lower() == "y":
                plot_transactions(df)

        elif choice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()