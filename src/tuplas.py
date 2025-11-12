"""
        Tuplas: LAs tuplas son listas de elementos que no cambian de tamaño. Las tuplas son listas inmutables
    se utilizan los (parentesis) para definir una tupla o la palabra reservada tuple
        
        Por ejemplo si tenemos un rectangulo que siempre va a tener cierto tamaño podemos asegurar que su tamaño
    no va cambiar si colocamos sus valores en una tupla
"""

# EJEMPLO DE TUPLA

dimensions = (200,50)
print(dimensions)
print(dimensions[0])
print(dimensions[1])

# dimensions[0]= 300 # NO SE PUEDE #TypeError

"""
    No podemos modificar una tupla directamente, lo que si podemos hacer es cambiar la asignacion a una variable que almacena una tupla

"""
print("Tupla original")
dimensions = (200,50)
print(dimensions)

print("Tupla vuelta a asignar")
dimensions = (400,100)
print(dimensions)