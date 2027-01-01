
import random
def play_game():
    lucky_num= random.randint(1,50)
    while True:
        num=int(input("Guess the number:"))
        if num==lucky_num:
            print("YOU guessed it right!")
            break
        elif num<lucky_num:
             print("Your guess is too low.Try again")
        else:
             print("Your guess is too high.Try again")
    print("Thank you for playing the game!")        
play_game()