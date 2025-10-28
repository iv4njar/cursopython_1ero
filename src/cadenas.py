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