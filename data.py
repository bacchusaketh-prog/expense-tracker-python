from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"

CATEGORY_OPTIONS = {
    "I": "Income",
    "E": "Expense"
}


def get_date(prompt, allow_default=False):
    date_str = input(prompt)

    if allow_default and not date_str:
        return datetime.today().strftime(DATE_FORMAT)

    try:
        valid_date = datetime.strptime(date_str, DATE_FORMAT)
        return valid_date.strftime(DATE_FORMAT)
    except ValueError:
        print("Invalid date format. Please use dd-mm-yyyy.")
        return get_date(prompt, allow_default)


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid number. Please enter a valid amount.")


def get_category():
    category = input("Enter category (I = Income, E = Expense): ").upper()

    if category in CATEGORY_OPTIONS:
        return CATEGORY_OPTIONS[category]

    print("Invalid category. Please enter I or E.")
    return get_category()


def get_description():
    return input("Enter description (optional): ")