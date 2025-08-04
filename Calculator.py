#prompt user to enter two numbers
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
#prompt user to enter mathematical operation
operator=input("Enter mathematical operation:")

if(operator == "+"): print(f"{num1} + {num2} = {num1 + num2}")
elif(operator == "-"): print(f"{num1} - {num2} = {num1 - num2}")
elif(operator == "x" or operator == "*"): print(f"{num1} x {num2} = {num1 * num2}")
elif(operator == "/"): print(f"{num1} / {num2} = {num1 / num2}")
else: print("Enter valid Mathematical operation")