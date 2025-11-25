"""

    Estructura basica del while


    conditional =  booleano  # True o False

    while conditional:
        actions

"""

# While infinito

while True:
    try:
        number = int(input("\nIngrese un numero entre 25 y 50 :"))
        
        if number >= 25 and number <= 50:
                print(f"\nEl numero {number} estas en el rango")
                break
        else:
                print(f"\nEl numero {number} no estas en el rango")
    except ValueError:
        print("\nCaracter invalido, por favor ingrese un numero entero")
        continue

print("____________________________________________________________________________")

print(" hola esme ")