# Unit Converter

A command-line program that converts length, weight and temperature from a menu, shows every result to two decimal places, and handles wrong input without crashing.

**Built for:** Workora Python Development, Task 1 (Command-Line Unit Converter)

![The tool running in a terminal](screenshot.png)

## What it does

- 14 conversions in three groups: length, weight and temperature
- One function for each conversion, using exact factors
- Refuses temperatures below absolute zero
- Reads amounts with spaces, minus signs and commas (1,500 and 1,00,000 both work)
- Shows each result to two decimal places
- Wrong menu choices, empty answers and words never crash it; 0 or q quits

## Run it

1. Install Python 3.10 or newer.
2. Start the menu: `python converter.py`.
3. Make the sample run below: `python converter.py --replay data/sample-session.txt`.
4. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task. All 16 pass.
- I also tested by hand: -40 Celsius gives -40.00 Fahrenheit, 212 Fahrenheit gives exactly 100.00 Celsius, and -459.67 Fahrenheit is accepted as absolute zero.
- I replayed `data/wrong-inputs.txt` (empty answers, letters, nan, inf, 1e999, temperatures below absolute zero). Every wrong answer shows a message and there is no Traceback.

## Sample run

```
Unit converter: choose a number, then type the amount.
  Length                       Weight                       Temperature
  1  km to miles               7  kg to pounds             11  Celsius to Fahrenheit
  2  miles to km               8  pounds to kg             12  Fahrenheit to Celsius
  3  m to feet                 9  g to ounces              13  Celsius to Kelvin
  4  feet to m                10  ounces to g              14  Kelvin to Celsius
  5  cm to inches
  6  inches to cm
  0  quit
Choose a conversion (0 to quit): 1
Amount in km: 21.1
  21.10 km = 13.11 miles
Choose a conversion (0 to quit): 11
Amount in Celsius: 37
  37.00 Celsius = 98.60 Fahrenheit
Choose a conversion (0 to quit): 7
Amount in kg: 65
  65.00 kg = 143.30 pounds
Choose a conversion (0 to quit): seven
  'seven' is not a menu number: type a number from 0 to 14.
Choose a conversion (0 to quit): 15
  There is no option 15: choose a number from 0 to 14.
Choose a conversion (0 to quit): 3
Amount in m: 1,500
  1500.00 m = 4921.26 feet
Choose a conversion (0 to quit): 5
Amount in cm: 12cm
  '12cm' is not a number: type digits only, for example 12.5.
Choose a conversion (0 to quit): 14
Amount in Kelvin: -5
  -5.00 Kelvin is below absolute zero (-273.15 Celsius), so it cannot exist.
Choose a conversion (0 to quit): 0
Done: 4 conversions. Goodbye.
```

## What this project taught me

The conversions themselves were easy, one line each. The new part for me was handling wrong input: I learned to use try and except so that letters, empty answers or a temperature below absolute zero show a clear message instead of crashing the program. The hardest part was the temperature check, because -459.67 Fahrenheit is exactly absolute zero and a tiny rounding error in floating point numbers could reject it by mistake. Next I would add a fourth group, such as speed or area, and a history of the conversions done in one session.