# Slot Machine

A simple Python command-line slot machine game.

## Overview

This project simulates a slot machine where the player:
- deposits a starting balance,
- chooses 1 to 3 winning lines,
- places a bet per line,
- spins the reels,
- receives payouts for matching symbols across a line.

## Features

- deposit validation
- line selection (1 to 3)
- bet validation and balance checking
- random slot spin outcome
- winning line detection
- repeated play until the player quits or balance reaches zero

## Requirements

- Python 3.7 or later

No external packages are needed.

## Run the game

Open a command prompt in this project folder and run:

```bash
python slot_machine.py
```

## Gameplay

1. Deposit money to start.
2. Choose how many horizontal lines to bet on (1 to 3).
3. Enter a bet amount per line.
4. The game spins the slot machine.
5. If all symbols match on a selected line, you win.

## Rules

- Minimum bet per line: $1
- Maximum bet per line: $100
- Total bet = bet per line × number of lines
- A matching row of symbols counts as a win
- Payouts are based on symbol value

## Symbol payouts

- `A` = 5× bet
- `B` = 4× bet
- `C` = 3× bet
- `D` = 2× bet

## Example

If you bet $5 on 2 lines and a winning line contains three `B` symbols, you win $20 for that line.

## Notes

- The game will continue until you decide to stop or your balance is exhausted.
- Keep the bet within your available balance.

## License

This repository does not include a license file. Add one if you want to share or publish this project openly.
