#Dataset

#Variables
year_of_interest = int(input("Enter the year of interest: "))

#Variables of min and max life
max_life = 0
min_life = 999999999
max_current_year = ""
max_current_country = ""
min_current_year = ""
min_current_country = ""

#Variables to calculate average and sum
average = 0
sum = 0
count = 0

#Variables for the year of interest
max_year_country = ""
min_year_country = ""
max_year_life = 0
min_year_life = 999999999


#Open the file
with open("life-expectancy.csv") as file:
    #Omit the first line
    next(file)
    #Read each line in the file
    for i in file:
        parts = i.split(",")
        country = parts[0]
        id_country = parts[1]
        year = int(parts[2])
        life = float(parts[3])
        #Overall max life
        if life > max_life:
            max_life = life
            max_current_year = year
            max_current_country = country
        #Overall min life
        if life < min_life:
            min_life = life
            min_current_year = year
            min_current_country = country
        #Average life expectancy
        if year == year_of_interest:
            count += 1
            sum += life
            average = sum / count
            #Obtain the max and min life from country
            if life > max_year_life:
                max_year_life = life
                max_year_country = country
            if life < min_year_life:
                min_year_life = life
                min_year_country = country
             
#Print the max overall
print(f"The overall max life expenctacy is: {max_life} from {max_current_country} in {max_current_year}")  
#Print the min overall         
print(f"The overall min life expenctacy is: {min_life} from {min_current_country} in {min_current_year}")       
#Print the average life expectancy
print()
print(f"For the year {year_of_interest}: ")
print(f"The average life expectancy across all countries was {average:.2f}")
print(f"The max life expectancy was in {max_year_country} with {max_year_life}")
print(f"The min life expectancy was in {min_year_country} with {min_year_life}")

        
    



        

      






        
        
    
    



        


        




