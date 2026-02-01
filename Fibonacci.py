def Fibonacci(n):
    prev = 0;
    curr = 1;
    for i in range(0, n):
        print(curr)
        temp = curr;
        curr = curr + prev;
        prev = temp;

userInput = int(input("How many numbers do you want?"))

Fibonacci(userInput)
        
