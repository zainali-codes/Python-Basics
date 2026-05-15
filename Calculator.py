#Calculator

num1=  int(input("Enter the first number: "))
num2=  int(input("Enter the second number: "))
operation= input("Enter the operation you want to perform: (+,-,*,/,//,%): ")

if operation=="+":
    add= num1+ num2
    print(add)

elif operation=="-":
    subtract= num1-num2
    print(subtract)

elif operation=="*":
    multiply= num1*num2
    print(multiply)

elif operation=="/":
    if num1<=num2:
        print("Enter the num1 greater than num2.")
    else:
        divide= num1/num2
        print(divide)

elif operation=="//":
    floor_division= num1//num2
    print(floor_division)

elif operation=="%":
    modulus= num1%num2
    print(modulus)

else:
    print("Enter the following operation (+,-,*,/,//,%)")