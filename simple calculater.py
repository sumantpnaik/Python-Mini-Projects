#simple calculater

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mult(a,b):
    return a*b

def div(a,b):
    return a/b

def display_menu():
    print("### simple calculater ###")
    print("1. addition")
    print("2. substraction")
    print("3. multiplication")
    print("4. division")
    print("5. quit")
    

while(True):
    display_menu()
    choice = int(input("enter your choice: "))

    if choice in {1, 2, 3, 4}:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

    if choice==1:
        print("Result: ", add(a,b))
    elif choice == 2:
        print("Result: ", sub(a,b))
    elif choice == 3:
        print("Result: ", mult(a,b))
    elif choice == 4:
        print("Result: ", div(a,b))
    elif choice == 5:
        print("quiting....")
        break
    else:
        print("invalid choice...Try again")
