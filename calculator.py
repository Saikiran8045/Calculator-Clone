def add(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def subtract(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        result -= num
    return result

def multiply(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

def divide(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        if num == 0:
            return "Cannot divide by zero"
        result /= num
    return result

def get_numbers():
    nums = []
    while True:
        num_input = input("Enter a number (or type 'done' to finish): ")
        if num_input.lower() == 'done':
            break
        try:
            num = float(num_input)
            nums.append(num)
        except ValueError:
            print("Invalid input. Please enter a number.")
    return nums

while True:
    print("\n--- Python Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose an operation (1-5): ")

    if choice == '5':
        print("Thanks for using the calculator. Goodbye!")
        break

    if choice in ['1', '2', '3', '4']:
        numbers = get_numbers()
        if len(numbers) < 2:
            print("Please enter at least two numbers.")
            continue

        if choice == '1':
            print("Result:", add(numbers))
        elif choice == '2':
            print("Result:", subtract(numbers))
        elif choice == '3':
            print("Result:", multiply(numbers))
        elif choice == '4':
            print("Result:", divide(numbers))
    else:
        print("Invalid choice. Please select a valid option.")