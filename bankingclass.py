import time

""" Incorparated classes, wrappers, decarators, functions, and parameters """

class Money:
    def __init__(self, country, color, amount):
        self.country = country
        self.color = color
        self.amount = amount

    def decorator(function):
        def wrapper(*args, **kwargs):
            print("Logging in ...")
            time.sleep(5)

            result = function(*args, **kwargs)

            print("Session Expired\nLogging out ...")
            return result

        return wrapper

    def account_login(self, name):
        print(f"Login Successful: {name}!")
        time.sleep(5)

    def find_tax(self, percent=.33):
        print(f"Tax rate is now at {percent:.0%}")
        taxed_amount = self.amount * percent
        new_amount = self.amount - taxed_amount
        print(f"After taxes: ${new_amount:.2f}")

    def money_color(self):
        allowed = ["green", "blue"]
        not_allowed = ["silver", "copper"]

        color_choice = input(
            "Choose the color of your currency: "
        ).strip().casefold()

        if color_choice in allowed:
            print("Currency option is APPROVED")
        elif color_choice in not_allowed:
            print("Currency is NOT APPROVED ... cash only")
        else:
            print("Not Accepted Here")

    def global_currency(self):
        currency_location = input(
            "What country is this currency from: "
        ).strip().casefold()

        us_names = {
            "usa",
            "united states",
            "united states of america",
            "america"
        }

        if currency_location in us_names:
            print("This is USD")
        else:
            print("Currency is foreign")


@Money.decorator
def bank_info():
    twenty = Money("Jamaica", "Green", 100)

    twenty.account_login("Fitz")
    twenty.global_currency()
    twenty.money_color()
    twenty.find_tax()


bank_info()
