#Human resources
#Open the file
with open("hr_system.txt") as file:
    next(file)
    #Read each line in the file
    for i in file:
        parts = i.split()
        name = parts[0]
        ID = int(parts[1])
        charge = parts[2]
        salary = float(parts[3])
        #print the output
        payment_month = salary / 24
#       payment_twice = payment_month / 2
        if "engineer" in charge.lower():
            payment_month += 1000
        print(f"{name} (ID: {ID}), {charge} - ${payment_month:.2f}")
        
    



        

      






        
        
    
    



        


        




