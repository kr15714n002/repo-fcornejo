#Test append y listas

palabra = "rectangulos"
lista = []
palabra2 = "jesuschrist"

for i, letra in enumerate(palabra):
    if palabra2.lower()[i] == palabra.lower()[i]:
        lista.append(letra.upper())
    elif palabra2.lower()[i] in palabra.lower()[i]:
        lista.append(letra.lower())
    else:
        lista.append("_")
    print("Coincidencia " + " ".join(lista))
print(f"Godbye!")

    



        
        
    
    



        


        




