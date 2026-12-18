

"""conversions.py: one function for each conversion, and the table the menu is built from."""
from __future__ import annotations

# Exact by definition: an inch is exactly 2.54 cm, a pound exactly 0.45359237 kg.
METRES_PER_MILE = 1609.344
METRES_PER_FOOT = 0.3048
CM_PER_INCH = 2.54
KG_PER_POUND = 0.45359237
GRAMS_PER_OUNCE = 28.349523125          # an ounce is 1/16 of a pound

ABSOLUTE_ZERO_C = -273.15               # the coldest possible temperature, in degrees Celsius


# ------------------------------------------------------------------------------ length
def km_to_miles(km: float) -> float:
    """Kilometres to miles."""
    return km * 1000 / METRES_PER_MILE


def miles_to_km(miles: float) -> float:
    return miles * METRES_PER_MILE / 1000


def metres_to_feet(metres: float) -> float:
    return metres / METRES_PER_FOOT


def feet_to_metres(feet: float) -> float:
    return feet * METRES_PER_FOOT


def cm_to_inches(cm: float) -> float:
    return cm / CM_PER_INCH


def inches_to_cm(inches: float) -> float:
    return inches * CM_PER_INCH


# ------------------------------------------------------------------------------ weight
def kg_to_pounds(kg: float) -> float:
    return kg / KG_PER_POUND


def pounds_to_kg(pounds: float) -> float:
    return pounds * KG_PER_POUND


def grams_to_ounces(grams: float) -> float:
    return grams / GRAMS_PER_OUNCE


def ounces_to_grams(ounces: float) -> float:
    return ounces * GRAMS_PER_OUNCE


# ------------------------------------------------------------------------------ temperature
def check_not_below_absolute_zero(celsius: float, shown: str):
    """Raise ValueError if a temperature (already in Celsius) is colder than absolute zero.
    shown is the temperature as the user typed it, such as '-500.00 Fahrenheit', for the message."""
    # the tiny tolerance stops float rounding from rejecting -459.67 Fahrenheit, which is exactly absolute zero
    if celsius < ABSOLUTE_ZERO_C - 1e-9:
        raise ValueError(f'{shown} is below absolute zero (-273.15 Celsius), so it cannot exist.')


def celsius_to_fahrenheit(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f'{celsius:.2f} Celsius')
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    celsius = (fahrenheit - 32) * 5 / 9
    check_not_below_absolute_zero(celsius, f'{fahrenheit:.2f} Fahrenheit')
    return celsius


def celsius_to_kelvin(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f'{celsius:.2f} Celsius')
    return celsius + 273.15


def kelvin_to_celsius(kelvin: float) -> float:
    celsius = kelvin - 273.15
    check_not_below_absolute_zero(celsius, f'{kelvin:.2f} Kelvin')
    return celsius


# ------------------------------------------------------------------------------ the menu's table
CONVERSIONS = [
    ('Length', 'km', 'miles', km_to_miles),
    ('Length', 'miles', 'km', miles_to_km),
    ('Length', 'm', 'feet', metres_to_feet),
    ('Length', 'feet', 'm', feet_to_metres),
    ('Length', 'cm', 'inches', cm_to_inches),
    ('Length', 'inches', 'cm', inches_to_cm),
    ('Weight', 'kg', 'pounds', kg_to_pounds),
    ('Weight', 'pounds', 'kg', pounds_to_kg),
    ('Weight', 'g', 'ounces', grams_to_ounces),
    ('Weight', 'ounces', 'g', ounces_to_grams),
    ('Temperature', 'Celsius', 'Fahrenheit', celsius_to_fahrenheit),
    ('Temperature', 'Fahrenheit', 'Celsius', fahrenheit_to_celsius),
    ('Temperature', 'Celsius', 'Kelvin', celsius_to_kelvin),
    ('Temperature', 'Kelvin', 'Celsius', kelvin_to_celsius),
]