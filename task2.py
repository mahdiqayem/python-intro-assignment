# Task 2: Functions and Classes


def count_and_return_vowels(text):
    """
    Counts the number of vowels (a, e, i, o, u) in the given text (case-insensitive) and returns the count and list of vowels.
    """
    vowels = [ch for ch in text if ch.lower() in "aeiou"]
    return len(vowels), vowels


print(count_and_return_vowels("Hello World"))   # output: (3, ['e', 'o', 'o'])
print(count_and_return_vowels("Programming"))   # output: (3, ['o', 'a', 'i'])
print(count_and_return_vowels("OpenAI"))        # output: (4, ['O', 'e', 'A', 'I'])


def sum_of_even_numbers(limit):
    """
    Calculates the sum of even numbers up to a given limit using a while loop.
    """
    total = 0
    n = 2
    while n <= limit:
        total += n
        n += 2
    return total


print(sum_of_even_numbers(10))  # output: 30
print(sum_of_even_numbers(5))   # output: 6
print(sum_of_even_numbers(1))   # output: 0


class BankAccount:
    """
    A simple bank account with deposit, withdraw, and balance check.
    """

    def __init__(self, initial_balance):
        # Set the starting balance when the account is created
        self.balance = initial_balance

    def deposit(self, amount):
        # Add money to the account
        self.balance += amount

    def withdraw(self, amount):
        # Remove money only if sufficient funds exist
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount

    def get_balance(self):
        # Return the current balance
        return self.balance


account = BankAccount(100)
print(account.get_balance())   # output: 100
account.deposit(50)
print(account.get_balance())   # output: 150
account.withdraw(30)
print(account.get_balance())   # output: 120
account.withdraw(200)          # Should print: "Insufficient funds"
print(account.get_balance())   # output: 120
