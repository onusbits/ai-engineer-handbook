# Topic: 1.1.2 OOP (classes and objects)
# Run: uv run stage-01/1.1.2-oop/notify_wallet.py
# Use case: an app sends notifications (email or SMS) and keeps a user wallet


class Notifier:
    """Parent class: every notifier has a user and a send() method."""

    def __init__(self, user: str):
        self.user = user  # data stored inside the object

    def send(self, text: str) -> str:
        raise NotImplementedError("child class must write send()")


class EmailNotifier(Notifier):  # child class: inherits from Notifier
    def send(self, text: str) -> str:
        return f"Email to {self.user}: {text}"


class SmsNotifier(Notifier):
    def send(self, text: str) -> str:
        return f"SMS to {self.user}: {text}"


class Wallet:
    def __init__(self, balance: int = 0):
        self._balance = balance  # _ means "private, do not touch from outside"

    @property
    def balance(self) -> int:  # read-only value, used like wallet.balance
        return self._balance

    def pay(self, amount: int) -> None:
        if amount > self._balance:
            raise ValueError("Not enough balance")
        self._balance -= amount


def main() -> None:
    # Polymorphism: same send() call, different behaviour for each object
    for notifier in [EmailNotifier("Ravi"), SmsNotifier("Ravi")]:
        print(notifier.send("Order shipped"))

    wallet = Wallet(500)
    wallet.pay(200)
    print("Balance:", wallet.balance)
    try:
        wallet.pay(1000)
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
