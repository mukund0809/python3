import random
def factorial(n):
  if (n < 0):
    raise Exception("Factorial is not defined for negtive numbers.")
  out = 1;
  while (n > 0):
    out = out * n;
    n = n - 1;
  return out;


def combination(n, r):
  return factorial(n)/(factorial(r) * factorial(n-r))
  
def permutation(n, r):
  return factorial(n)/factorial(n-r)

def printDown(n):
  while (n > 0):
    print(n**2, n);
    n = n - 1;


def numberGuess(maxAttempts):
  secret = random.randint(1, 10);
  for numAttempts in range(1, maxAttempts+1):

    numberGuess = int(input("Enter a number from 1 to 10: "));
    print(f"{numAttempts}")
    if (numAttempts == maxAttempts):
      print(f"You have exceeded the number of attempts provided: {maxAttempts}")
      break;

    
    if (numberGuess > secret):
      print("Your number is too high")
    elif (numberGuess < secret):
      print("Your number is too low")
    else:
      print("Your answer is correct")
      break;

  return secret;



  
  



  
def main():
    # aNumber = int(input("Enter a number: "))
    # print(factorial(aNumber))
    # num1 = int(input("Enter the first number: "))
    # num2 = int(input("Enter the second number: "))
    # print("Combinatorics value is ", combination(num1, num2))
    # print("Permutation value is", permutation(num1, num2))
    # printDown(aNumber);
    maxAttempts = int(input("How many attempts do you need?"));
    secret = numberGuess(maxAttempts);
    print(f"The correct answer was {secret}");
    
    


if __name__ == "__main__":
    main()

