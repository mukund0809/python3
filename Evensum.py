def sum(n):
    x=0
    for i in range (1, n+1):
        if i%2==0:
            x=x+i
    return x
    

userInput = input("Enter a number to find the even sum. ")

while True:
    try:
        value = int(userInput)
        print(sum(value))
        break;
    except ValueError:
        print("Number must be an integer.")
        break;
    





    



