"""
    NUMEROS

    Integers

    Podemos hacer cualquier tipo de operacion algebraica con ellos
    Suma(+) Resta(-) Multiplicacion(*) Division (/) Elevar al a una potencia o obtener modulo

"""

number_1 = 35
number_2 = 15

sum = number_1+number_2
dif = number_1-number_2
mult = number_1*number_2
div = number_1/number_2
power = number_1**2
modulo =number_1%number_2

print("sum" , sum,type(sum))
print("dif" , dif,type(dif))
print("mult" , mult,type(mult))
print("div" , div,type(div))
print("power 2" , power,type(power))
print("modulo" , modulo,type(modulo))



"""
    Tomar en cuanta que que en ocasiones podemos obtener un numero
    arbitrario de numeros decimales en la respuesta 

    Esto pasa en muchos lenguajes ded programacion pero
    no debemos preocuparnos
"""
print(0.2+0.1)


# IMPRIMIR LA EDAD DE ALGUIEN

age = 33
message = "charly tiene "+ str(age)+ " años."
print(message)

"""
    TypeError : Pasa cuando python no puede reconocer el tipo de informacion que se esta utilizando
    
    Se soluciona con un metodo de conversion de numero a string

    Built-in-Method
            srt()
"""

message_f= f"Charly tiene {age} años."
print(message_f)