print("================================")
print("       MATHS MADE EASY")
print("================================")

print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. power")
print("6. Divison")
print("7. Exit")

choice = input("\nChoose an option (1-5): ")

if choice == "7":
    print("Thank you for using Maths Made Easy!")

elif choice in ["1", "2", "3", "4","5","6"]:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Answer:", num1 + num2)

    elif choice == "2":
        print("Answer:", num1 - num2)

    elif choice == "3":
        print("Answer:", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Answer:", num1 / num2)
        else:
            print("Cannot divide by zero!")
    elif choice =="5":
        print("Answer:", num1**num2)
    elif choice =="6":
        if num2 !=0:
            print("Answer:", num1%num2)
        else :
            print("Cannot divide by zero")

else:
    print("Invalid option!")