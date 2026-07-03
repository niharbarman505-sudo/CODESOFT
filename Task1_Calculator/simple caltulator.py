import math

history = []

while True:

    print("\nSIMPLE CALCULATOR")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. Square Root")
    print("8. View History")
    print("9. Clear History")
    print("10. Exit")

    try:
        choice = int(input("\nEnter Choice: "))

        if choice == 10:
            print("\nThank You For Using Calculator!")
            break

        elif choice == 8:

            if len(history) == 0:
                print("\nNo History Found!")

            else:
                print("\nHISTORY")

                for item in history:
                    print(item)

        elif choice == 9:

            history.clear()
            print("\nHistory Cleared Successfully!")

        elif choice == 7:

            num = float(input("Enter Number: "))

            if num < 0:
                print("Cannot Find Square Root of Negative Number!")

            else:
                result = math.sqrt(num)

                calculation = f"√{num} = {result}"

                print("Result =", result)

                history.append(calculation)

        elif choice in [1, 2, 3, 4]:

            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if choice == 1:

                result = num1 + num2
                calculation = f"{num1} + {num2}"

                while True:
                    more = input("Add another number? (y/n): ").lower()

                    if more == "y":
                        num = float(input("Enter Number: "))
                        result += num
                        calculation += f" + {num}"

                    else:
                        break

            elif choice == 2:

                result = num1 - num2
                calculation = f"{num1} - {num2}"

                while True:
                    more = input("Subtract another number? (y/n): ").lower()

                    if more == "y":
                        num = float(input("Enter Number: "))
                        result -= num
                        calculation += f" - {num}"

                    else:
                        break

            elif choice == 3:

                result = num1 * num2
                calculation = f"{num1} × {num2}"

                while True:
                    more = input("Multiply another number? (y/n): ").lower()

                    if more == "y":
                        num = float(input("Enter Number: "))
                        result *= num
                        calculation += f" × {num}"

                    else:
                        break

            elif choice == 4:

                if num2 == 0:
                    print("Error! Division By Zero Not Allowed!")
                    continue

                result = num1 / num2
                calculation = f"{num1} ÷ {num2}"

                while True:
                    more = input("Divide by another number? (y/n): ").lower()

                    if more == "y":
                        num = float(input("Enter Number: "))

                        if num == 0:
                            print("Error! Division By Zero Not Allowed!")
                            continue

                        result /= num
                        calculation += f" ÷ {num}"

                    else:
                        break

            calculation += f" = {result}"

            print("Result =", result)

            history.append(calculation)

        elif choice == 5:

            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Power: "))

            result = num1 ** num2

            calculation = f"{num1}^{num2} = {result}"

            print("Result =", result)

            history.append(calculation)

        elif choice == 6:

            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if num2 == 0:
                print("Error! Modulus By Zero Not Allowed!")
                continue

            result = num1 % num2

            calculation = f"{num1} % {num2} = {result}"

            print("Result =", result)

            history.append(calculation)

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please Enter Valid Numbers Only!")

    except Exception as e:
        print("Unexpected Error:", e)