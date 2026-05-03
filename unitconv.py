def length_converter():
    print("\n--- Length Converter ---")
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")
    print("3. Centimeter to Meter")
    print("4. Meter to Centimeter")

    choice = int(input("Choose an option: "))
    value = float(input("Enter value: "))

    if choice == 1:
        print("Result:", value / 1000, "km")
    elif choice == 2:
        print("Result:", value * 1000, "m")
    elif choice == 3:
        print("Result:", value / 100, "m")
    elif choice == 4:
        print("Result:", value * 100, "cm")
    else:
        print("Invalid choice!")


def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Gram to Kilogram")
    print("2. Kilogram to Gram")
    print("3. Pound to Kilogram")
    print("4. Kilogram to Pound")

    choice = int(input("Choose an option: "))
    value = float(input("Enter value: "))

    if choice == 1:
        print("Result:", value / 1000, "kg")
    elif choice == 2:
        print("Result:", value * 1000, "g")
    elif choice == 3:
        print("Result:", value * 0.453592, "kg")
    elif choice == 4:
        print("Result:", value / 0.453592, "lb")
    else:
        print("Invalid choice!")


def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")

    choice = int(input("Choose an option: "))
    value = float(input("Enter temperature: "))

    if choice == 1:
        print("Result:", (value * 9/5) + 32, "°F")
    elif choice == 2:
        print("Result:", (value - 32) * 5/9, "°C")
    elif choice == 3:
        print("Result:", value + 273.15, "K")
    else:
        print("Invalid choice!")


# Main Program
while True:
    print("\n===== Unit Converter =====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")

    main_choice = int(input("Choose a category: "))

    if main_choice == 1:
        length_converter()
    elif main_choice == 2:
        weight_converter()
    elif main_choice == 3:
        temperature_converter()
    elif main_choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")