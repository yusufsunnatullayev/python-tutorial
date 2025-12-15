######### INT 🚩 ##########

# 1 - Problem 🚩
# Sum of digits
# Input: n = 583

def sum_of_digits(number=583):
    res = 0

    for num in str(number):
        res += int(num)
    print(res)

# 2 - Problem 🚩
# Reverse integer (no string)
# Input: n = 90750

def reverse_integer(number=90750):
    print(int(str(number)[::-1]))

# 3 - Problem 🚩
# Check prime
# Input: n = 47

def check_prime(number=47):
    res = True

    if number <= 1:
        res = False
    else:
        for i in range(2, int(number**0.5) + 1):
            if number % i == 0:
                res = False
                break

    print(res)

# 4 - Problem 🚩
# Count set bits (binary)
# Input: n = 29

def count_set_bits(number=29):
    print(bin(number))

# 5 - Problem 🚩
# Find GCD
# Input: a = 48, b = 18

def find_gcd(a=48, b=18):
    res = []

    for i in range(1, a // 2 + 1):
        if a % i == 0 and b % i == 0:
            res.append(i)
            
    print(max(res))

# 6 - Problem 🚩
# Check palindrome number
# Input: n = 1221

def check_palindrome_number(number=1221):
    reversed = int(str(number)[::-1])

    print(number == reversed)

# 7 - Problem 🚩
# Largest digit
# Input: n = 97426

def largest_digit(number=97426):
    res = 0

    for num in str(number):
        if res < int(num):
            res = int(num)

    print(res)

# 8 - Problem 🚩
# Integer → binary manually
# Input: n = 13

def int_to_binary(number=15):
    res = []

    while number > 0:
        res.append(str(number % 2))
        number = number // 2

    res.reverse()
    print(''.join(res))

# 9 - Problem 🚩
# Armstrong number
# Input: n = 153

def armstrong_number(number=153):
    sum_of_numbers = 0
    res = False

    num_str = str(number)

    for num in num_str:
        sum_of_numbers += pow(int(num), 3) 

    if number == sum_of_numbers:
        res = True

    print(res)

# 10 - Problem 🚩
# Count digit 7 in number
# Input: n = 707172

def count_digit_in_number(number=707172):
    n = 7
    res = 0

    number_str = str(number)

    for num in number_str:
        if str(num) == str(n):
            res += 1

    print(res)