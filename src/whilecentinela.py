# While con centinela

"""
    Sumar n numeros hasta que el usuario escriba la palabra exit
    Decir cuantos numeros ingreso el usuario.
    Cual es el minimo y cual es maximo


"""

print("\n Captura de importes. Bienvenidos ala calculadora de paulo")
print("Para  salir en cualquier momentos escribe la palabra 'exit")

conteo = 0
sum = 0.0
max = None
min = None

while True:

    
        user_input = input("ingresa una cantidad: ")
        if user_input == "exit":
            break
    
        try:
            qnty = float(user_input)
        except:
            print("ingresa uun valor valido")
            continue

        conteo+=1
        sum+=qnty

        if min is None or qnty < min:
            min = qnty
        if min is None or qnty > max:
            max = qnty

    

