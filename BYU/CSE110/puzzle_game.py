#Puzzle game

#MOTD
print("Welcome to the puzzle game!")

#Instrucions

#1. If a word is not coincident the result will be printed with in underscores
#2. If you guess a word that contains letters in common they will print in lowercase in the same orden that you enter the word
#3. If you guess a word that contains letters in commin in the same order that the secret word they will print in uppercase 


#Variables
secret = "amen"
guess = ""
count = 0
pista = []

while guess != secret:
    guess = str(input("What is your guess?: ").lower())
    count = count + 1

    
    if len(guess) == 4:
        if guess == secret:
            print(f"You guess the word at the {count} intent, amazing!")
        else:
            print(f"Correct! you word had letters in common")
            for i, letra in enumerate(guess):
                if letra == secret[i]:
                    pista.append(letra.upper())
                elif letra in secret:
                    pista.append(letra.lower())
                else:
                    pista.append("_")
            print("Pista: " + " ".join(pista))
            pista.clear()    
    else:
        print(f"The secret word has 4 letters!, try again ")
print(f"Godbye!")



        
        
    
    



        


        




