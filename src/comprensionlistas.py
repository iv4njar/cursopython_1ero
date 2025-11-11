"""
    Un list comprehension combina el for loop y la creación de nuevos elementos a una sola línea de código.
    y automaticamente agrega los nuevos elementos a una lista, sin tener que usar el método append().
    Esto hace que el código sea más conciso y legible.

"""
# Generar una lista con los cuadrados de los numeros del 1 al 10 usando list comprehension
squares = [number**2 for number in range(1,11)]
print(squares)

# Generar una lista con los numeros pares entre el 0 y el 10 usando list comprehension
evensnumbers = [number for number in range(0,11) if number % 2 == 0]
print(evensnumbers)

# Generar una lista con los numeros impares entre el 0 y el 10 usando list comprehension
oddnumbers = [number for number in range(0,11) if number % 2 == 1]
print(oddnumbers)

