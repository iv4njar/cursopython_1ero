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