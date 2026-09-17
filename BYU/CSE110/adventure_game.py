#The game is about to ask to the user for the choise to save his/her family

#I studied about the cicle while, in order to make the game more dinamic with the user experience and I added to the 
# code

#I wasn't be able to share my code wity my family because they have not Python installed, but is fun for me!

#Variables

car_decision = "kitchen".lower()
bike_decision = "frank".lower()
scooter_decision = "walmart".lower()

#Cicle while loop

while True:
    
    # Main question, when the user get a wrong answer the code backs to the begin

    question = str(input("You are in a lonley city and you need to rescue your family, you have a CAR, a BIKE and a SCOOTER, what is you choise?: "))
    question = question.lower()
    
    #Game section

    #Car choose section

    if question == "car":
        answer_decision = input(f"The car has not gasoline, do you want to continue with this decision? (YES/NO): ").lower()
        if answer_decision == "yes":
            car_decision = (input(f"There is a badget of gasoline hidden in your home, where do you think it is? (KITCHEN or YARD?): "))
            if car_decision == "kitchen".lower():
                print(f"True! go to take the gasoline and rescue your family!")
                break
            else:
                print(f"Wrong answer! You must choose again!")
                continue
        else:
            print(f"OK, you can choose again!")
            continue

    #Bike choose question

    elif question == "bike":
        answer_decision = input(f"There's no bike at home!, there is two posibilities to find one near you! (NEIGHBOR/FRIEND): ").lower()
        if answer_decision == "neighbor":
            bike_decision = (input(f"What is the name of the neighbor can help you? (FRANK or STEVEN?): "))
            if bike_decision == "frank".lower():
                print(f"True!, go to find the bike with Frank and rescue your family!")
                break
            else:
                print(f"Wrong answer! You must choose again!")
                continue
        else:
            print(f"Wrong answer! You must choose again!")
            continue
    
    #Scooter choose question

    else:
        answer_decision = input(f"The scooter has not batteries!, where do to go to find batteries? (STORE/MARKET): ").lower()
        if answer_decision == "store":
            scooter_decision = (input(f"where do you think you can find batteries? (WALMART or JCYPENNY?): "))
            if scooter_decision == "walmart".lower():
                print(f"True!, go to obtain the batteries in walmart and rescue your family!")
                break
            else:
                print(f"Wrong answer! You must choose again!")
                continue
        else:
            print(f"Wrong answer! You must choose again!")
            continue




        




