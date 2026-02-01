import random


def roulette(): 
  bullet_position = random.randint(1,6)
  current_chamber = 1
  alive = True

  while alive:
    input("Press Enter to pull the trigger.");
    if (current_chamber != bullet_position):
        print("You survived this round ")
        current_chamber += 1
    
    else:
      print(f"You lost!!! The secret chamber was {bullet_position}")
      alive = False;

 

  return bullet_position;


def main():
  secret_chamber = roulette();
  print(f"Game over, the secret chamber was {secret_chamber}");

  # inputkey = str(input("Yes or No?"))
  # if (inputkey == "Yes"):
  # roulette();
 
  while (True):
     inputkey = str(input("Yes or No?"))
     if (inputkey == "Yes"):
        roulette()
     else:
        break;

if __name__ == "__main__":
    main()

