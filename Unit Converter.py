print("1. cm to m  2. m to cm  3. kg to g  4. g to kg")
choice = input("Choose conversion: ")
value = float(input("Enter value: "))
if choice == '1':
    print("Result:", value / 100, "m")
elif choice == '2':
    print("Result:", value * 100, "cm")
elif choice == '3':
    print("Result:", value * 1000, "g")
elif choice == '4':
    print("Result:", value / 1000, "kg")
else:
    print("Invalid choice")
