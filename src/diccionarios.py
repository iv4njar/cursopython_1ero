# Diccionario simple

aliens = {'color': 'verde','puntos': 5}
print(aliens['color'])


# the simpliest dictionary

alien_1 = {'color': 'yellow'}
print(alien_1['color'])

# Acceder a los valores de un diccionario

print(alien_1['color'])
print(aliens['puntos'])

# Diccionario vacio

alien_2 = {}

# modificar valores en un diccionario

alien_2 = {'color': 'brown'}
print(alien_2['color'])
alien_2['color'] = 'red'
print(alien_2['color']) 

# agregar nuevos valores a un diccionario

alien_2['x_position'] = 0
alien_2['y_position'] = 25
alien_2['points'] = 10
print(alien_2)

# Dictionary to store similar objects

favorite_lenguages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

# print(f"Sarah's favorite lenguage is {favorite_lenguages['sarah']} ")

# Loop through all key-value pairs in a dictionary

for key, value in favorite_lenguages.items():
    print(f"El lenguaje favorito de {key.upper()} es {value.title()}")

    
