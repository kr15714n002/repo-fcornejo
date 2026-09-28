# Guess my game
import random

keep_playing = "yes"

while keep_playing == "yes":

    secret_number = random.randint(1,100)
    guess_number = -1
    count = 0

    while guess_number != secret_number:
        guess_number = int(input("Whats is your guess?: "))
        count = count + 1
        
        if guess_number < secret_number:
            print(f"The number is higher!")
        elif guess_number > secret_number:
            print(f"The number is lower!")
        else:
            print(f"You guess the number at the {count} intent")
    
    keep_playing = input("Wouyld you like play another game? (yes/no)")
print(f"Godbye!")
    
    



        


        




