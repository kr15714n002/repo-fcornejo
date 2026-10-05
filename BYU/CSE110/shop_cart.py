# Shopping cart

#This week I learned about a zip function to call into the for cicle two lists!!

#List of options
cart = []
options = ["Add item", "View cart", "Remove item", "Compute total", "Quit"]
#Selection empty for the user take the option
selection = ""
#human_count = 0
new_item = ""
price = []
item_price = 0
sum = 0

#Enter if the user don't select "quit"
while selection != 5:
     #Reset human_count when the user back to the begin, and list again
     human_count = 0
     print()
     #List the available options with human_count
     print(f"Please select one of the following: ")
     for i in options:
          human_count += 1
          print(f"{human_count} - {i}")
     #User's choise 1 to 5
     selection = int(input("What is your choise?: "))
     if selection == 1:
          #Save new_item in a variable to store with .append in cart list
          new_item = str(input("What item would you like to add: "))
          item_price = float(input(f"What is the price of the {new_item}: ")) 
          cart.append(new_item)
          price.append(item_price)
          print(f"{new_item} has been added to the cart")
     elif selection == 2:
          #If the user had 0 elements in the cart
          if len(cart) == 0:
               print(f"You don't have any items in you cart")
          #Listing the items of the cart > to 0
          else:
               human_count = 0
               print(f"The contents of the shopping cart are:\n")
               #Print the updated cart in a for cicle groping two lists
               for updated_cart, updated_price in zip(cart, price):
                    human_count += 1
                    print(f"{human_count} - {updated_cart} - ${updated_price}")
     elif selection == 3:
          #If the user had 0 elements in the cart
          if len(cart) == 0:
               print(f"You don't have items to remove, your cart is empty")
          else:
               #Back again to the human_count to 0
               human_count = 0
               
               print(f"You have the followinf articles:\n")
               #Print the updated cart in a for cicle groping two lists
               for updated_cart, updated_price  in zip(cart,price):
                    #Establish human_count to 1 and compare with items
                    human_count += 1
                    print(f"{human_count} - {updated_cart} - ${updated_price}")
          
               print()
               #Save the variable choise and rest -1 to find the index and remove the item and the price
               choise = int(input("What item you want to remove?: "))
               index = choise - 1 
               remove_item = cart.pop(index)
               remove_price = price.pop(index)
               print(f"The item has been removed")
               
     elif selection == 4:
          #If the user had 0 elements in the cart
          if len(cart) == 0:
               print(f"You don't have any items to calculate")
          else:
               #Establish human_count to 1 and compare with items
               human_count = 0
               
               #Sum each price in a for cicle
               for updated_price in price:
                    sum += updated_price 
               print(f"The totam price is ${sum}")   
     else:
          print(f"You entered an invalid option")
          
print(f"Thank you. Goodbye")
    




        

      






        
        
    
    



        


        




