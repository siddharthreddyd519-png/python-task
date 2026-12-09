# Python Functions - Today's Assignment
# File: functionsprac.py

# 1. Display a sentence using name and age
def details(name, age):
    return f"{name} is {age} years old."


print(details("Siddharth", 21))


# 2. Find the last digit of a number
def last_digit(num):
    return abs(num) % 10


print(last_digit(12345))


# 3. Find the sum of the digits
def sum_digits(num):
    num = abs(num)
    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num //= 10

    return total


print(sum_digits(1234))


# 4. Reverse a number
def reverse_number(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10

    return sign * reversed_num


print(reverse_number(1234))


# 5. Check whether a number is a palindrome
def is_palindrome_number(num):
    if num < 0:
        return False

    original = num
    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10

    return original == reversed_num


print(is_palindrome_number(121))
print(is_palindrome_number(123))


# 6. Reverse a string
def reverse_string(text):
    reversed_text = ""

    for char in text:
        reversed_text = char + reversed_text

    return reversed_text


print(reverse_string("python"))


# 7. Count vowels in a string
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    return count


print(count_vowels("alphabet"))


# 8. Check whether a string contains only digits
def is_digits(text):
    return text.isdigit()


print(is_digits("12345"))
print(is_digits("123abc"))


# 9. Count the words in a sentence
def count_words(text):
    words = text.split()
    return len(words)


print(count_words("Python is interesting"))


# 10. Find the smallest value in a list
def find_smallest(numbers):
    if not numbers:
        raise ValueError("The list must not be empty.")

    smallest = numbers[0]

    for num in numbers:
        if num < smallest:
            smallest = num

    return smallest


print(find_smallest([10, 5, 20, 3, 8]))


# 11. Sum all positive numbers in a list
def sum_positive(numbers):
    total = 0

    for num in numbers:
        if num > 0:
            total += num

    return total


print(sum_positive([-2, 5, 10, -3, 4]))


# 12. Count how many times a value occurs in a list
def count_occurrences(numbers, value):
    count = 0

    for num in numbers:
        if num == value:
            count += 1

    return count


print(count_occurrences([1, 2, 3, 2, 2, 4], 2))


# 13. Create a new list containing only even numbers
def get_even_numbers(numbers):
    even_numbers = []

    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers


print(get_even_numbers([1, 2, 3, 4, 5, 6]))


# 14. Find the longest name in a list
def longest_name(names):
    if not names:
        raise ValueError("The list must not be empty.")

    longest = names[0]

    for name in names:
        if len(name) > len(longest):
            longest = name

    return longest


print(longest_name(["Ravi", "Siddharth", "Anu", "Krishna"]))


# 15. Convert Celsius to Fahrenheit
# Formula: F = (C * 9/5) + 32
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


print(celsius_to_fahrenheit(25))


# 16. Calculate the area of a circle
# Formula: Area = pi * radius ** 2
import math


def circle_area(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative.")

    return math.pi * radius ** 2


print(circle_area(5))


# 17. Calculate the final price after a discount
def final_price(price, discount_percent):
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100.")

    discount = price * discount_percent / 100
    return price - discount


print(final_price(1000, 20))


# 18. Print a multiplication table up to 10
def multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


multiplication_table(5)


# 19. Check whether a number is prime
def is_prime(num):
    if num < 2:
        return False

    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            return False

    return True


print(is_prime(7))
print(is_prime(12))


# 20. Library fine calculator
# Assumption: the library charges Rs. 5 for each day a book is late.
def calculate_fine(days_late):
    fine_per_day = 5

    if days_late <= 0:
        return 0

    return days_late * fine_per_day


def display_fine_details(member_name, book_title, days_late):
    fine = calculate_fine(days_late)

    print(f"Member: {member_name}")
    print(f"Book: {book_title}")
    print(f"Days late: {days_late}")
    print(f"Fine: Rs. {fine}")


display_fine_details("Siddharth", "Python Basics", 4)
