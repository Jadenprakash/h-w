# Program to validate age and check even/odd

try:
    age = int(input("Enter your age: "))

    # Validate age
    if age < 0 or age > 120:
        print("Error: Invalid age entered. Age must be between 0 and 120.")
    else:
        print("Valid age entered:", age)

        # Check even or odd
        if age % 2 == 0:
            print("The age is EVEN.")
        else:
            print("The age is ODD.")

except ValueError:
    print("Error: Please enter a valid integer for age.")
