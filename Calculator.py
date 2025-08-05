while True:
    print("CALCULATOR")
    print("0 : ADDITION")
    print("1 : SUBTRACTION")
    print("2 : MULTIPLICATION")
    print("3 : DIVISION")
    print("4 : EXPONENTIATION")
    print("=======================")

    op = int(input("Enter the operation number: "))
    x1 = float(input("Enter the first number: "))
    x2 = float(input("Enter the second number: "))
    
    if op == 0: 
        print(f"{x1} + {x2} = {x1 + x2}")
        print("=======================")
        
    elif op == 1: 
        print(f"{x1} - {x2} = {x1 - x2}")
        print("=======================")

    elif op == 2: 
        print(f"{x1} * {x2} = {x1 * x2}")
        print("=======================")

    elif op == 3: 
        if x2 == 0:
            print("Invalid operation! Division by zero is not allowed.")
        else:
            print(f"{x1} / {x2} = {x1 / x2}")
            print("=======================")

    elif op == 4: 
        print(f"{x1} ** {x2} = {x1 ** x2}")
        print("=======================")
        
    k = int(input("Do you want to continue? (0 = No / 1 = Yes): ")) 

    if k == 0:
        break

print("Calculator closed.")
