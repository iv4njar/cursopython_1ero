cars = ["audi","bmw","subaru","tesla","mercedes"]

for car in cars:
    if car == "bmw" or car == "subaru":
        print(car.upper())
    
    else:
        print(car.lower())

print("_______________________________________________________________")
"""
    El condicional es el corazon del if

"""


# EJEMPLOS DE CONDICIONALES

# Condicional que regresa un true
car_1 = "bmw"
print(car_1 == "bmw")

#Condicional que regresa un false
car_2 = "audi"
print(car_1 == "Audi")

car_3 = "Audi"
print(car_3.lower()== "audi")

# Condicional != para determinar desigualdad
requested_toppin = "mushroom"
if requested_toppin != "anchovies":
    print("Hold the anchovies")

# Comparaciones númericas

age = 18
print(age==18)

anwser = 17
if anwser != 42:
    print ("esa no es la respuesta") 

age = 19
print(age<21)

print("------------------------------------------------")
# Condicionales multiples

age_0 = 22
age_1 = 18

print(age_0<25 and age_1<20)
print(age_0<=20 and age_1<=18)


print("---------------------------------------------------")
# Preguntar si un valor esta en la lista

cars = ["micro","vocho","tsuru","chevy"]

print("vocho" in cars)
print("toyota" in cars)

print("---------------------------------------------------")
# Preguntar si un valor no esta la lista

alumnos = ["victor","ana","maiki","gera"]
user = "josue"

print(user not in alumnos)
print("maiki" not in alumnos)

print("----------------------------------------------------")
# Datos Booleanos

game_active = True
can_edit = False

print(game_active)
print(can_edit)
print("----------------------------------------------------")

"""
    Programa para podir a edad a un usuario que diga
    si el usuario es menor de edad o mayor de edad

"""
# Try except para evitar errores en la conversion de tipos

age = 0
try:
    age = int(input("Cual es tu edad?: "))
except Exception as err:
    age =-1

# if-elif-else para multiples condiciones

if age>=18 and age<=100:
    print("Eres mayor de edad")
elif age<18 and age>=0:
    print("Eres menor de edad")
elif age>100:
    print("tienes mas de un siglo vivo")
elif age<0:
    print("cometiste un error")

print("----------------------------------------------------")

"""
    Elabora un programa que contemple lo siguiente:
    Si la edad es menor a 4 años muestra un mensaje diciendo es gratuito
    si la edad es entre 4 y 18 muestra un mensaje diciendo que el costo es de 200
    si la edad es mayor a 18 muestra un mensaje diciendo que el costo es de 500
"""

user_age = 0
try:
    user_age = int(input("Cual es tu edad?: "))  
except Exception as err:
    user_age = -1

if user_age<4 and user_age>=0:
    print("La entrada es gratuita")
elif user_age>=4 and user_age<=18:
    print("El costo de la entrada es de 200")
elif user_age>18 and user_age<65:
    print("El costo de la entrada es de 500")
elif user_age>=65:
    print("La entrada es gratuita para personas de la tercera edad")
elif user_age<0:
    print("Cometiste un error") 


# multiples condiciones con if independientes
# else en ocasiones no es necesario, depende de la situacion
# como se va a evaluar cada if de manera independiente

print("----------------------------------------------------")

# Multiples condiciones 

guisos = ["deshebrada","salsa verde","picadillo"]

if "deshebrada" in guisos:
    print("hay deshebrada disponible".upper())
else:
    print("no hay deshebrada disponible")

if "salsa verde" in guisos:
    print("HAY SALSA VERDE DISPONIBLE".swapcase())
else:
    print("no hay salsa verde disponible")

if "picadillo" in guisos:
    print("hay picadillo disponible".title())
else:
    print("no hay picadillo disponible")  

if "mole" in guisos:
    print("hay mole disponible")
else:
    print("NO HAY MOLE DISPONIBLE")

print("----------------------------------------------------")

# Uso de if anidados (uso de elif)

guisos = ["deshebrada","salsa verde","picadillo"]

if "desehbrada" in guisos:
    print("hay deshebrada disponible")
elif "salsa verde" in guisos:
    print("hay salsa verde disponible")
elif "picadillo" in guisos:
    print("hay picadillo disponible")
elif "mole" in guisos:
    print("hay mole disponible")

print("----------------------------------------------------")

# listas vacias

guisos_sin=[]
if guisos:
    print("hay guisos disponibles")
else:
    print("no hay guisos disponibles")

guisos_con=["deshebrada","salsa verde","picadillo"]
if guisos_con: 
    print("hay guisos disponibles")
else:
    print("no hay guisos disponibles")  

print("----------------------------------------------------")
# Utilizando multiples listas

guisos_disponibles = ["deshebrada","salsa verde","picadillo"]
guisos_solicitados = ["barbacha","mole","salsa verde"]

print("Que guiso desea ordenar")
for guiso in guisos_solicitados:
    print(guisos_disponibles)
    if guiso in guisos_disponibles:
        print(f"Si tenemos {guiso}")
    else:
        message = """Lo siento, no tenemos {guiso} disponible"""