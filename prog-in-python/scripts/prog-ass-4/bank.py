
# Import ABC and abstractmethod
from abc import ABC, abstractmethod


# Abstract base class
class Bank(ABC):

    def basicinfo(self):
        """Print and return generic bank information."""
        print("This is a generic bank")
        return "Generic bank: 0"

    @abstractmethod
    def withdraw(self, amount):
        """Abstract method to be implemented by subclasses."""
        pass


# Swiss bank inherits from Bank
class Swiss(Bank):

    def __init__(self):
        # Initialize the account balance
        self.bal = 1000

    def basicinfo(self):
        """Print and return Swiss bank information."""
        print("This is the Swiss Bank")
        return "Swiss Bank: " + str(self.bal)

    def withdraw(self, amount):
        """Withdraw money if sufficient funds are available."""

        if amount <= self.bal:
            self.bal -= amount

            print(f"Withdrawn amount: {amount}")
            print(f"New Balance: {self.bal}")

            return self.bal

        else:
            print("Insufficient funds")
            return self.bal


# Driver Code
def main():
    assert issubclass(Bank, ABC), "Bank must derive from class ABC"

    s = Swiss()

    print(s.basicinfo())

    s.withdraw(30)
    s.withdraw(1000)


if __name__ == "__main__":
    main()
