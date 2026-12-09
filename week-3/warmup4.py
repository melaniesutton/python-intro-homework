number = int(input("Enter a number: "))

# Checks if number is positive or negative

if number == 0:
    print(f"{number} is zero. ")
elif number > 0:
    print(f"{number} is positive. ")
else:
    print(f"{number} is negative. ")


# Checks if number is odd or even

if number == 0:
    print(f"{number} is even. ")
elif number > 0 and number % 2 == 0:
    print(f"{number} is even")
elif number < 0 and number % 2 == 0:
    print(f"{number} is even. ")
elif number < 0 and number % 3 == 0:
    print(f"{number} is odd. ")
else:
    print(f"{number} is odd. ")
