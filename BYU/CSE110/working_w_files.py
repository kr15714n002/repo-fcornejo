people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

youngest_age = 9999999999
youngest_name = ""

for i in people:
    item = i.split()
    name = str(item[0])
    age = int(item[1])
    if age < youngest_age:
        youngest_age = age
        youngest_name = name
        
print(f"The youngest person is {youngest_name} with {youngest_age} years ")
    
    



        

      






        
        
    
    



        


        




