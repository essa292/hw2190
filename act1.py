# 1. Get odd numbers below a given value
user_input = int(input("Enter a number: "))
odd_numbers = [x for x in range(user_input) if x % 2 != 0]
print("Odd numbers below", user_input, ":", odd_numbers)

# 2. Capitalize first letter of each fruit
fruits = ["apple", "banana", "cherry", "mango", "grape"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Original fruits:", fruits)
print("Capitalized fruits:", capitalized_fruits)
