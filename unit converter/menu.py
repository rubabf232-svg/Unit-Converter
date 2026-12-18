"""menu.py: the menu, reading what the user types, and showing the results."""
from __future__ import annotations

import math

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature)."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


def read_choice(text: str) -> int | None:
    """Menu answer -> conversion number (1 to len(CONVERSIONS)), or None to quit."""
    last = len(CONVERSIONS)
    text = text.strip()
    if text.lower() in QUIT_WORDS:
        return None
    if not text:
        raise ValueError(f'Please type a number from 0 to {last}.')
    if not text.isdecimal():
        raise ValueError(f"'{text}' is not a menu number: type a number from 0 to {last}.")
    choice = int(text)
    if not 1 <= choice <= last:
        raise ValueError(f'There is no option {choice}: choose a number from 0 to {last}.')
    return choice


def read_number(text: str) -> float:
    """Amount typed by the user -> float. Commas are removed; empty, words, nan and inf are refused."""
    shown = text.strip()
    cleaned = shown.replace(',', '')
    if not cleaned:
        raise ValueError('Please type an amount, for example 12.5.')
    try:
        number = float(cleaned)
    except ValueError:
        raise ValueError(f"'{shown}' is not a number: type digits only, for example 12.5.") from None
    if not math.isfinite(number):
        raise ValueError(f"'{shown}' is not an amount you can convert: type a normal number, for example 12.5.")
    return number


def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    """10, 'km', 6.2137119, 'miles' -> '10.00 km = 6.21 miles' (never -0.00)."""
    if round(amount, 2) == 0:
        amount = 0.0
    if round(result, 2) == 0:
        result = 0.0
    return f'{amount:.2f} {unit_from} = {result:.2f} {unit_to}'


def run(ask, say) -> int:
    """Show the menu once, then ask for a choice and an amount again and again. Returns conversions done."""
    show_menu(say)
    done = 0
    while True:
        try:
            choice = read_choice(ask(PROMPT))
            if choice is None:
                break
            group, unit_from, unit_to, convert = CONVERSIONS[choice - 1]
            amount = read_number(ask(f'Amount in {unit_from}: '))
            result = convert(amount)
        except ValueError as err:
            say(f'  {err}')
            continue
        except (EOFError, KeyboardInterrupt):
            say('')
            break
        say('  ' + format_result(amount, unit_from, result, unit_to))
        done += 1
    return done