######### STRING 🚩 ##########

# 1 - Problem 🚩
# Count vowels
# Input: "Developer"

def count_vowels(text='Developer'):
    vowels = ['a', 'e', 'i', 'o', 'u']
    res = 0

    for char in text:
        if char.lower() in vowels:
            res += 1
            
    print(res)

# 2 - Problem 🚩
# Reverse each word
# Input: "hello world"

def reverse_each_word(word = 'hello world'):
    res = []

    for w in word.split():
        res.append(w[::-1])
    
    print(' '.join(res))


# 3 - Problem 🚩
# Check anagram
# Input: "listen", "silent"

def check_anagram(w1='listen', w2='silent'):
    res = False

    if ''.join(sorted(w1)) == ''.join(sorted(w2)):
        res = True

    print(res)


# 4 - Problem 🚩
# Most frequent character
# Input: "mississippi"

def most_frequent_char(word='mississippi'):
    obj = {}

    for char in word:
        if obj.get(char) is None:
            obj[char] = 1
        else:
            obj[char] = obj.get(char) + 1

    print(max(obj, key=obj.get))


# 5 - Problem 🚩
# Remove duplicates (preserve order)
# Input: "banana"

def remove_duplicates(word='banana'):
    res = []

    for char in word:
        if char not in res:
            res.append(char)

    print(''.join(res))

# 6 - Problem 🚩
# Replace digits with #
# Input: "Apt9Bldg12"

def replace_digit(word='Apt9Bldg12'):
    import re

    print(re.sub(r'\d+', "#", word))


# 7 - Problem 🚩
# Capitalize first letter of each word
# Input: "welcome to python"

def capitalize_first_letter(word='welcome to python'):
    res = []

    for w in word.split():
        res.append(w.capitalize())

    print(' '.join(res))


# 8 - Problem 🚩
# Palindrome ignoring spaces/case
# Input: "A man a plan a canal Panama"

def palindrome(text='A man a plan a canal Panama'):
    t = ''.join(text.split()).lower()
    reversed = ''.join(text.split())
    reversed.split().reverse()
    print(t == ''.join(reversed).lower())


# 9 - Problem 🚩
# Longest word in sentence
# Input: "Python makes development fun"

def longest_word(text='Python makes development fun'):
    longest_word = ''

    for w in text.split():
        if len(longest_word) < len(w):
            longest_word = w
    
    print(longest_word)


# 10 - Problem 🚩
# Count uppercase/lowercase/digits/spaces
# Input: "Hello World 2025"

def count_different_chars(text='Hello World 2025'):
    uppercase_count = 0
    lowercase_count = 0
    digits_count = 0
    spaces_count = 0

    for char in text:
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1
        elif char.isdigit():
            digits_count += 1
        elif char.isspace():
            spaces_count += 1
    
    print(uppercase_count, lowercase_count, digits_count, spaces_count)

# 11 - Problem 🚩
# Reverse a word with recursion
# Input: "yusuf"

def reverse_str(word='yusuf'):
    if word == '':
        return ''
    else:
        return word[-1] + reverse_str(word[:-1])

print(reverse_str())
