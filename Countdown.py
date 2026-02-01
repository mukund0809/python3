def numbers(n): 
   while (n > 0):
      print(n)
      n=n-1


userInput = ''
while True:
    userInput = input("Enter a number for countdown. To quit, press z ");
    if userInput == 'z':
        break;
    try:
        value = int(userInput)
        numbers(value)
    except ValueError:
        print("Invalid number format! Please enter a valid integer.")




