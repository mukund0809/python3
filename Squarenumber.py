def squareNumber(x):
    x=x**2
    return x
while True:
    userInput = int(input("Enter a number to be squared."))
    userInput1 = input("Do you want to quit, Yes or No.")
    if userInput1 == 'No':
        userInput = int(input("Enter a number to be squared."))
    elif userInput1 == 'Yes':
        break;
    
    print(squareNumber(userInput))
   