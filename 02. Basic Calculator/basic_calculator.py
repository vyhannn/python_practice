first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

print("\n----- Please choose a conversion type -----")
print("Addition: 1")
print("Subtraction: 2")
print("Multiplication: 3")
print("Division: 4")
print("Floor Division: 5")
print("Remainder: 6")
print("Exponentiation: 7")

choice_conversion = input("\nEnter your choice (1-7): ")

print("\n----- Please choose the order of conversion -----")
print("1. First number to second number")
print("2. Second number to first number")
choice_order = input("\nEnter your choice (1-2): ")

if choice_conversion == "1":
    if choice_order == "1":
        result = first_number + second_number
        print(f"\nThe result of adding is: {result:.2f}")
    elif choice_order == "2":
        result = second_number + first_number
        print(f"\nThe result of adding is: {result:.2f}")
elif choice_conversion == "2":
    if choice_order == "1":
        result = first_number - second_number
        print(f"\nThe result of subtracting is: {result:.2f}")
    elif choice_order == "2":
        result = second_number - first_number
        print(f"\nThe result of subtracting is: {result:.2f}")
elif choice_conversion == "3":
    if choice_order == "1":
        result = first_number * second_number
        print(f"\nThe result of multiplying is: {result:.2f}")
    elif choice_order == "2":
        result = second_number * first_number
        print(f"\nThe result of multiplying is: {result:.2f}")
elif choice_conversion == "4":
    if choice_order == "1":
        result = first_number / second_number
        print(f"\nThe result of dividing is: {result:.2f}")
    elif choice_order == "2":
        result = second_number / first_number
        print(f"\nThe result of dividing is: {result:.2f}")
elif choice_conversion == "5":
    if choice_order == "1":
        result = first_number // second_number
        print(f"\nThe result of floor dividing is: {result:.2f}")
    elif choice_order == "2":
        result = second_number // first_number
        print(f"\nThe result of floor dividing is: {result:.2f}")
elif choice_conversion == "6":
    if choice_order == "1":
        result = first_number % second_number
        print(f"\nThe result of finding the remainder is: {result:.2f}")
    elif choice_order == "2":
        result = second_number % first_number
        print(f"\nThe result of finding the remainder is: {result:.2f}")
elif choice_conversion == "7":
    if choice_order == "1":
        result = first_number ** second_number
        print(f"\nThe result of exponentiation is: {result:.2f}")
    elif choice_order == "2":
        result = second_number ** first_number
        print(f"\nThe result of exponentiation is: {result:.2f}")
