#Ask to the user for the choise to save his/her family

#Decision

#Variables

#question = str(input("You are in a lonley city and you need to rescue your family, you have a CAR, a BIKE and a SCOOTER, what ir you choise?: "))
#question = question.lower()
car_decision = "kitchen".lower()
bike_decision = "frank".lower()
scooter_decision = "walmart".lower()

#While loop

while True:
    question = str(input("You are in a lonley city and you need to rescue your family, you have a CAR, a BIKE and a SCOOTER, what is you choise?: "))
    question = question.lower()
    
    if question == "car":
        answer_decision = input(f"The car has not gasoline, do you want to continue with this decision? (YES/NO): ").lower()
        if answer_decision == "yes":
            car_decision = (input(f"There is a badget of gasoline hidden in your home, what is? (KITCHEN or YARD?): "))
            if car_decision == "kitchen".lower():
                print(f"Go to take the gasoline and rescue your family!")
                break
            else:
                print(f"Wrong answer!")
                #continue
        else:
            continue
    elif question == "bike":
        answer_decision = input(f"There's no bike at home!, there is two posibilities! (NEIGHBOR/FRIEND): ").lower()
        if answer_decision == "neighbor":
            bike_decision = (input(f"What is the name of the neighbor? (FRANK or STEVEN?): "))
            if bike_decision == "frank".lower():
                print(f"Go to find the bike with Frank and rescue your family!")
                break
            else:
                print(f"Wrong answer!")
                #continue
        else:
            continue
    else:
        answer_decision = input(f"The scooter has not batteries!, where do yo go to find batteries? (STORE/MARKET): ").lower()
        if answer_decision == "store":
            scooter_decision = (input(f"where do you think that a store have batteries?? (WALMART or JCYPENNY?): "))
            if scooter_decision == "walmart".lower():
                print(f"Go to obtain the batteries in walmart and rescue your family!")
                break
            else:
                print(f"Wrong answer!")
                #continue
        else:
            continue




        




