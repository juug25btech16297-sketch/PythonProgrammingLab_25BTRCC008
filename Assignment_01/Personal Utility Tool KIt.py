while True:
    print('''========== PERSONAL UTILITY TOOL ==========
    1. Celsius to Fahrenheit Conversion
    2. Fahrenheit to Celsius Conversion
    3. Calculate Area of Circle
    4. Calculate Area of Rectangle
    5.Exit''')
    choice = int(input("Enter your choice "))
    if choice == 1:
        celsius = float(input("Enter celsius value  "))
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"{celsius} degree celsius = {fahrenheit} degree farenheit")
    elif choice == 2:
        fahrenheit = float(input("Enter farenheit value  "))
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"{fahrenheit} degree fahrenheit = {celsius} degree celsius")
    elif choice == 3:
        radius = float(input("Enter the radius of the circle    "))
        area = 3.14*(radius**2)
        print(f"Area of circle = {area}")
    elif choice == 4:
        length = float(input("Enter length of the rectangle    "))
        breadth = float(input("Enter the breadth of the rectangle   "))
        area = length*breadth
        print(f"Area = {area}")
    elif choice == 5:
        exit()
    else:
        print("Invalid Choice")
