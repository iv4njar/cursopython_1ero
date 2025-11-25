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

print("----------------------------------------------------")

covenants_grunts = {
    "color": "orange",
    "height":"small",
    "weapon":"plasma",
    "heat_points":2,
    "health":3,
    "points":1,
    }

covenants_elites = {
    "color": "blue",
    "height":"tall",
    "weapon":"plasma sword",
    "heat_points":5,
    "health":6,
    "points":3,
}

covenant_jackal = {
    "color": "green",
    "height":"medium",
    "weapon":"plasma shield",
    "health":4,
    "heat_points":7,
    "points":2,
}

for key,value in covenants_grunts.items():
    print(f"{key}: {value}")
    
print("----------------covenants-1----------------")


# Desting
# estudiar listas de diccionarios
# estudiar listas en diccionarios
# estudiar diccionarios de diccionarios



covenants2 = [covenants_grunts, covenants_elites, covenant_jackal]
for covenant in covenants2:
    print(covenant)

print("------------------covenants-2-------------------")

covenants3 = [
    covenant_jackal,
    covenants_elites,
    covenants_grunts,
]

for aux in covenants3:
    print("\nCovenants: ", aux)
    for key,value in aux.items():
        print(f"{key}: {value}")
  

print("--------------covenants-3--------------------------")
covenants = {
    "grunts": covenants_grunts,
    "elites": covenants_elites,
    "jackal": covenant_jackal,
}

for covenant_type, covenant_info in covenants.items():
    print(f"\nCovenant type: {covenant_type}")
    for key, value in covenant_info.items():
        print(f"{key}: {value}")

print("-----------------------------------------------------")

# diccionarios de diccionarios

sensors = {
    'sensor_1': {
        'type': 'temperature',
        'location': 'engine',
        'reading': '85C',
    },
    'sensor_2': {
        'type': 'pressure',
        'location': 'tire',
        'reading': '32psi',
    },
    'sensor_3': {
        'type': 'humidity',
        'location': 'cabin',
        'reading': '45%',
    },
}

print("sensor_1 : ", sensors['sensor_1'])
print("sensor_2 : ", sensors['sensor_2'])
print("sensor_3 type : ", sensors['sensor_3']["type"])

# investigar metodo get() de los diccionarios