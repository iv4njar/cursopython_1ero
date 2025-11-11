# LISTAS
"""
    Las listas nos permiten almancenar informacion en un lugar, la cantidad que tengas: ya sean pocos elementos o millones de elementos.

    Se recomienda nombrar la variable del tipo de lista en PLURAL

    En python los corchetes {} indican o definen una lisata
    los elementos en una lista se separan por comas

    Ejemplo:
"""

bicycles=["trek","cannondale","redline","giant"]
print(bicycles, type(bicycles))
print(bicycles[-2].title(), type(bicycles[-2]))
print(bicycles[-3].title(), type(bicycles[-3]))
print(bicycles[-4].title(), type(bicycles[-4]))

message = "My first bicycle was a "+bicycles[0]
print(message)


# AGREGAR ELEMENTOS A UNA LISTA

motorcycles = ["honda","Yamaha","suzuki"]
print("Lista original",motorcycles)

motorcycles.append("motito")
print("Lista despues del append:",motorcycles)

"""
    El metodo append() agrega 
    elementos al final de la lista
"""

# CREAR UNA LISTA VACIA DE MANERA DINAMICA

cars= []
print("Lista de carros",cars)
cars.append("bmw")
print("Lista de carros",cars)
cars.append("audi")
print("Lista de carros",cars)
cars.append("toyota")
print("Lista de carros",cars)

# AGREGAR ELEMENTOS EN UNA POSICION ESPECIFICA

print(motorcycles)
motorcycles.insert(0,"ducati")
print(motorcycles)
motorcycles.insert(1,"motota")
print(motorcycles)  


# ELIMINAR ELEMENTOS DE UNA LISTA USANDO DEL 
# (Statement)
print("lista original de las motocicletas", motorcycles)
del motorcycles[0]
print("Lista despues de eliminar el primer elemento",motorcycles)

# ELIMINAR ELEMENTOS USANDO EL METODO POP()

print("----------------------------POP-----------------------------------")
print("Lista original antes de usar el pop()",motorcycles)
popmotorcycles = motorcycles.pop(1)
print("lista de motocicletas despues de usar pop(:)",motorcycles)
print("motocicleta eliminada: ",popmotorcycles)

print(motorcycles)
motorcycles.remove("motito")
print(motorcycles)

"""
    print()
    type()      Built-in
    str()
    len()

"""
"""
    insert()
    append()
    pop()           Metodos de las listas
    remove()
    sort()
    reverse()

"""
# ORDENAR LISTAS permanentemente


carros = ["bmw","kia","toyota","ford"]
print(carros)
carros.sort(reverse=True)
print(carros)

# CANTIDAD DE ELEMENTOS EN UNA LISTA (len())

print(len(carros))

favorite_colors=["verde","azul","negro","rojo","celeste"]
print(favorite_colors   )
favorite_colors.reverse()
print(favorite_colors)

sorted_student=favorite_colors

print(sorted_student)

"""
    Las listas tambien almacenar numeros y de hecho son muy utiles para eso

"""

# METODO range()
# Nos ayuda a generar facilmente series de numeros
# Ejmplo

print("numeros del 0 al 10")
for number in range(11):
    print(number)

print("----------------------------")

first_10numbers = list(range(1,11))
print(first_10numbers)

print("----------------------------")

print("imprime los numeros del 1 al 5")
for number in range(1,6):
    print(number)

numbers1_5 = list(range(1,6))
print(numbers1_5)
print("----------------------------")

print("imprime los numeros pares entre el 0 y el 10")
for number in range(0,11,2):
    print(number)   

numeros_pares = list(range(0,11,2))
print(numeros_pares)
print("----------------------------")

print("imprime los numeros impares entre el 1 y el 10")
for number in range(1,11,2):
    print(number)

numeros_impares = list(range(1,11,2))
print(numeros_impares)
print("----------------------------")

print("tabla del 5")
for number in range(0,51,5):
    print(number)

tabla_del_5 = list(range(0,51,5))
print(tabla_del_5)
print("----------------------------")

print("tabla del 3")
for number in range(0,31,3):
    print(number)

tabla_del_3 = list(range(0,31,3))
print(tabla_del_3)  
print("----------------------------")

print("Generar una lista con los cuadrados de los numeros del 1 al 10")
squares = []
for number in range(1,11):
    square = number**2
    squares.append(square)

print(squares)

# otros metodos built-in

digits = [1,2,3,4,5,6,7,8,9,10]
print("lista de digitos:",digits)
print("minimo:",min(digits))
print("maximo:",max(digits))
print("suma:",sum(digits))