"""
    Slicing a list

"""

players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players," lista completa")
print(players[0:3])  # primeros tres elementos de la lista

print("slice: ",players[1:4])  # elementos desde el indice 1 hasta el 3
print("slice: ",players[:5])  # elementos desde el inicio 
print("slice: ",players[2:])  # elementos desde el 2 en adelante
print("----------------------------------------------------")
print("slice: ",players[-3:])  # ultimos tres elementos de la lista


# Slicing en un for loop
print("----------------------------------------------------")
print("Los primeros tres jugadores son:")
for player in players[:3]:
    print(player.title())

# copiar una lista completa usando slicing
players_copy = players[:]
print("lista copiada con slicing: ",players_copy)


players_copy = list(players)  # otra forma de copiar una lista
print("lista copiada con list(): ",players_copy)

players_copy = players.copy()  # otra forma de copiar una lista
print("lista copiada con copy(): ",players_copy)

cars = ["bwm","toyota","volkkswagen","porche"]
print(cars)
