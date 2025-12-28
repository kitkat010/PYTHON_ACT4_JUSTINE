class EmptyListError(Exception):
    """Custom exception when list is empty."""
    pass


def get_number(prompt):
    """Safely get an integer value from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter an integer value.")


def display_list(numbers):
    print("----------------------------------------")
    print("Number List:")
    print(numbers)
    print("----------------------------------------")


# =========================
# INPUT AND STORE DATA
# =========================
numbers = []

while True:
    try:
        n = int(input("Enter number of elements: "))
        if n <= 0:
            raise ValueError
        break
    except ValueError:
        print("Invalid input! Please enter a positive integer.")

for i in range(n):
    num = get_number(f"Enter number {i + 1}: ")
    numbers.append(num)

# =========================
# MAIN PROGRAM LOOP
# =========================
while True:
    display_list(numbers)

    print("Choose an action:")
    print("1 - Calculate sum and average")
    print("2 - Divide two numbers")
    print("3 - Access element by index")
    print("4 - Add a new number")

    try:
        choice = int(input("Enter your choice: "))

        if not numbers:
            raise EmptyListError("Error: The list is empty!")

        # OPTION 1: SUM & AVERAGE
        if choice == 1:
            total = sum(numbers)
            average = total // len(numbers)   # integer division
            print(f"Sum: {total}")
            print(f"Average: {average}")

        # OPTION 2: DIVISION
        elif choice == 2:
            i = int(input("Enter index of numerator: "))
            j = int(input("Enter index of denominator: "))
            result = numbers[i] // numbers[j]  # integer division
            print(f"Result: {result}")

        # OPTION 3: ACCESS ELEMENT
        elif choice == 3:
            idx = int(input("Enter index to access: "))
            print(f"Value at index {idx}: {numbers[idx]}")

        # OPTION 4: ADD NUMBER
        elif choice == 4:
            new_num = get_number("Enter new number: ")
            numbers.append(new_num)
            print("Number added successfully!")

        else:
            print("Invalid menu choice!")

    except ValueError:
        print("Error: Invalid input!")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed!")
    except IndexError:
        print("Error: Index out of range!")
    except EmptyListError as e:
        print(e)
    finally:
        print("\n----------------------------------------")

    cont = input("Do you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("\nProgram terminated!")
        break
