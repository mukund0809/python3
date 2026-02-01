import math

def countDigits(num):
    count = 0;
    while num >= 1:
        num = math.floor(num/10)
        count = count + 1
    return count

while True:
    userInput = int(input("Choose an integer."))
    print (countDigits(userInput))
    userInput1 = input("Do you want to continue, yes or no?")
    if userInput1 != "yes":
        break;






    

    
    
