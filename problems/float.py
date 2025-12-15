######### FLOAT 🚩 ##########
import math

# 1 - Problem 🚩
# Round float manually
# Input: x = 3.141592

def round_float(x=3.141592):
    print(round(x))


# 2 - Problem 🚩
# Celsius → Farenheit
# Input: c = 36.6

def celsius_to_farenheit(c=36.6):
    res = (c * 9/5) + 32
    print(round(res, 2))

# 3 - Problem 🚩
# Compound interest
# Input: P = 1000, r = 5%, t = 3 yrs
# For: A = P(1 + r/n) power of nt

def compound_interest(P=1000, r=5, t=3, n=1):
    r = r / 100  # convert percent to decimal
    A = P * (1 + r/n) ** (n * t)
    print(A)


# 4 - Problem 🚩
# Distance between two points
# Input: (x1, y1) = (2.5, 4.0), (x2, y2) = (7.0, 1.5)

def distance_between_two_points(x1=2.5, y1=4.0, x2=7.0, y2=1.5):
    sub_x = pow((x1 - x2), 2)
    sub_y = pow((y1 - y2), 2)
    res = pow((sub_x + sub_y), 0.5)
    print(round(res, 2))

# 5 - Problem 🚩
# Extract integer & fractional part
# Input: x = 12.987

def extract_int_and_fractional_part(x=12.987):
    fractional_part, int_part = math.modf(x)
    print(fractional_part, int_part)

# 6 - Problem 🚩
# Avoid scientific notation
# Input: x = 5.5e3

def avoid_scientific_notation(x=5.5e3):
    print(f"{x:.7f}")

# 7 - Problem 🚩
# Multiply floats with precision
# Input: a = 2.345, b = 4.678

from decimal import Decimal, getcontext

def multiply_floats_with_precision(a=2.345, b=4.678):
    a = Decimal(a)
    b = Decimal(b)

    print(a * b)

# 8 - Problem 🚩
# Compare floating numbers
# Input: a = 0.1 + 0.2, b = 0.3

def compare_floating_numbers(a=0.1 + 0.2, b=0.3):
    print(a == b)


# 9 - Problem 🚩
# Area of circle
# Input: r = 7.2

def area_of_circle(r=7.2):
    res = 3.14 * pow(r, 2)
    print(res)

area_of_circle()

# 10 - Problem 🚩
# Float hours → hh:mm:ss
# Input: hours = 3.75

def float_to_hours(h=3.75):
    def add_zero(num):
        if num < 10:
            return f"0{round(num)}"
        return round(num)

    fract_part1, int_part1 = math.modf(h)
    hours = add_zero(int_part1)
 
    fract_part2, int_part2 = math.modf(fract_part1 * 60)
    minutes = add_zero(int_part2)

    seconds = add_zero(fract_part2)

    print(f"{hours}:{minutes}:{seconds}")