import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1
ROWS = 3
COLS = 3

symbol_counts = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8,
}

symbol_values = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []

    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)

    return columns


def print_slot_machine(columns):
    for row in range(len(columns[0])):
        row_symbols = [column[row] for column in columns]
        print(" | ".join(row_symbols))


def deposit():
    while True:
        amount = input("Enter deposit amount: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            print("Amount must be greater than 0.")
        else:
            print("Please enter a valid whole number.")


def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            print(f"Please enter a number between 1 and {MAX_LINES}.")
        else:
            print("Please enter a valid whole number.")


def get_bet(balance, lines):
    while True:
        amount = input(f"Enter bet amount per line (${MIN_BET}-${MAX_BET}): $")
        if amount.isdigit():
            amount = int(amount)
            total_bet = amount * lines
            if amount < MIN_BET or amount > MAX_BET:
                print(f"Bet must be between ${MIN_BET} and ${MAX_BET}.")
            elif total_bet > balance:
                print(f"Total bet of ${total_bet} exceeds your balance of ${balance}.")
            else:
                return amount
        else:
            print("Please enter a valid whole number.")


def play_again():
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main():
    print("Welcome to the Python Slot Machine!")
    balance = deposit()

    while balance > 0:
        print(f"\nCurrent balance: ${balance}")
        lines = get_number_of_lines()
        bet = get_bet(balance, lines)
        total_bet = bet * lines

        print(f"Betting ${bet} on {lines} line(s) for a total of ${total_bet}.")
        slots = get_slot_machine_spin(ROWS, COLS, symbol_counts)
        print("\n--- SLOT MACHINE ---")
        print_slot_machine(slots)
        print("--------------------")

        winnings, winning_lines = check_winnings(slots, lines, bet, symbol_values)
        balance += winnings - total_bet

        if winnings > 0:
            print(f"You won ${winnings}! Winning line(s): {', '.join(map(str, winning_lines))}")
        else:
            print("No winning lines this spin.")

        print(f"Balance after spin: ${balance}")

        if balance <= 0:
            print("You have run out of money. Game over.")
            break

        if not play_again():
            break

    print(f"Thank you for playing! Final balance: ${balance}")


if __name__ == "__main__":
    main()
