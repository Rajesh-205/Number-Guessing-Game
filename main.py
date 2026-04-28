import random

print("|| WELCOME TO NUMBER GUESSING GAME ||")
print("I have selected a number between 1-50...\nCan u guess it ??")

def numGuess():
    number = random.randint(1,50)
    
    attempts = 1
    while True:
        guess = int(input("Enter your guess : "))
        if number < guess :
            print("Too high ! Try again.")
            attempts += 1
        elif number > guess :
            print("Too low ! Try again.") 
            attempts += 1
        else:
            print("WOW !! You guessed the number correctly :)")
            break
    print("Total attempts :",attempts)

numGuess()
