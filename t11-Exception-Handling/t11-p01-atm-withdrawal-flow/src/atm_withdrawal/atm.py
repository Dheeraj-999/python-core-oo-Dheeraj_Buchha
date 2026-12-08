"""ATM withdrawal rules that turn errors into friendly messages."""


def atm_withdraw(balance: int, user_input: str) -> str:
    """Withdraw an amount entered as text and return the customer message.

    The ``try`` block only converts the text to a number. The ``except``
    block handles that specific failure, and the ``else`` block runs only
    when the conversion succeeded.
    """
    try:
        # int() raises ValueError when the text contains letters.
        amount = int(user_input)
    except ValueError:
        # Catch only the expected error instead of a bare except.
        return "Please enter a valid number"
    else:
        # This branch runs only when no exception was raised.
        if amount > balance:
            return f"Insufficient funds. Balance: {balance}"
        return f"Dispensed {amount}. Balance: {balance - amount}"
