"""
    Un string es de manera sencilla una serie de caracteres
    
    En python todo lo que se ENCUENTRE DENTRO DE COMILLAS SIMPLES ''
    O DOBLES COMILLAS "" es considerado un string

    por ejemplo
        "Esto es un string"
        'Esto tambien es un string'

        'Le dije a mi amigo, "Python es mi lenguaje favorito!"'

        "El lenguaje 'Pyhon' lleva el nombre en honor a Monty Python, no por la serpiente"
 """

 # STRINGS

name = "clase de programacion"
print(name)
print()
print(name.title())
print()
print(name)

"""
    Un metodo es una accion que python puede realizar en un fragmento de datos o sore una variable

    El punto (.) despues de una varibale string seguido del metodo title() dice que se tiene que 
    ejecutar el metodo title() de la variable name

    Todos los metodos van seguidos de parentesis proque en ocasiones necesitan informacion
    adicional para funionar, lo cual iria dentro de los parentesis

    En esta ocasion el metodo .title() no requiere informacion adicional para ejecutarse.

"""

 # OTROS METODOS

print("para mayusculas", name.upper())
print("Para minusculas", name.lower())



# CONCATENACION

first_name = "charly"
last_name = "mercury"

fullname = first_name + " " + last_name

print(fullname)

print("Hola","¡"+fullname.title()+"!")

message="Hola","¡"+fullname.title()+"!"
print(message)


# WHITESPACES

"""
    Whitespaces se refiere a cualquier caracter que no se imprime, es decir, un espacio en blanco,
    un tabulador o un salto de linea. Los whitespaces se utilizan comúnmente para organizar
    las salidas en pantalla de tal manera que sea mas amigable de leer o ver para los usuarios
"""

print("Python")  
print("\tPython") # tabulador de python
print("\t\tPython") # tabulador de python

print("Lenguajes: \n\tPython\n\tJava\n\tJavaScript") # Salto de linea

# Eliminacion de espacios en blanco
favorite_lenguage = " Python "
print(favorite_lenguage)
print(favorite_lenguage.rstrip()) # Quita espacios ala derecha
print(favorite_lenguage.lstrip()) # Quita espacios ala izquierda
print(favorite_lenguage.strip()) # Quita espacios

# SYNTAX ERROR con strings
print("\nSyntax: Error con String")
message = 'Una fortaleza de python es su comunidad activa. '
print(message)

"""
    F-Strings

"""

firstname= "charly"
lastname="mercury"
fullname= f"{firstname.title()} {lastname}"
print(fullname)

"""
    Ejercicio
    Imprime el nombre de un personaje famoso y una
    cita famosa que haya dicho.

    Ejemplo:

        "Charly mercury una vez dijo, el 103 es mi grupo favorito"

"""

famoso = "Socrates"
frase = '"Solo sé que no sé nada"'

fullfrase = f"{famoso} una vez dijo: {frase}"
print(fullfrase)