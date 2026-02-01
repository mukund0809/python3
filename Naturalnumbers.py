def natural(n, ending):
    counter = n
    while (counter>=1):
        print(counter)
        counter = counter - 1;
        if counter == ending-1:
            break;


userInput = int(input("What number do you want?"))

ending =  int(input("Which number do you want to stop at?"))




natural(userInput, ending)
