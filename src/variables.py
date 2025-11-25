message = "This is y first variable."
another_message = "Variable are used to store informat."

print(message)
print(another_message)

print(message, another_message)

python_message = "Hola amigo python"
print(python_message, "charly")
print(python_message, "Mercury")
print(python_message, "Paulo coello")

# print(python_message)


"""
    Tracerback: Es un registro de donde el interprete tuvo
    problemas al intentar ejecutar el codigo.

    Ejemplo:

        Traceback (most recent call last):
            File "C:\Users\iv4na\py_proyectsM\test_proyect\src\variables.py", line 14, in <module>
            print(python_mesage)
                    ^^^^^^^^^^^^^
            NameError: name 'python_mesage' is not defined. Did you mean: 'python_message'?



    NameError: significa que olvidamos establecer el valor a una varibale antes de ultilizar
    o que cometimos un error al ingresar el nombre de una variable 

"""