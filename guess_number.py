import random
import os

def clean():
    os.system('cls' if os.name == 'nt' else 'clear')
   
def game(life):
    guess = 0
    number_to_guess = random.randint(1,100)
    while life > 0 and number_to_guess != guess:
        print(f"you have {life} attempts remaining to guess the number: ")
        guess = int(input("please guess a number 1-100 : "))
        if guess == number_to_guess:
            print("you win")
            return
        elif guess > number_to_guess:
            print("too high")
            life -= 1
        elif guess < number_to_guess:
            print("too low")
            life -= 1
        elif life == 0:
            print("out of lives you lose")
    if life == 0:
        print(f"the number was {number_to_guess}")
                
print("welcom to number guesss game:")
print("i am thinking number between 1 to 100:")
level = input("choose 'easy' or 'difficult' level: ").lower()
attempte = 10 if level == "easy" else 5

while True:
    game(attempte)
    restart = input("play again? (y/n):").lower()
    if restart == "y":
        print("thanks for playing!")
        break
    else :
        clean()
        print("thanks for playing!")
        break
                
