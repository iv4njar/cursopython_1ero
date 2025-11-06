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

