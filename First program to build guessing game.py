import random
number=random.randint(1,10)
while True:
    guess=input("enter the guessing between 1 to 10(or q is quit to game): ")

    if guess == "":
        print("Empty number -try again")
        continue

    if guess == "q":
       print("Game Exit")
       break
    guess=int (guess)
    if guess == number:
        print("You win")
        break

    elif guess<number:
        print("To low")

    else:
        print("To high")