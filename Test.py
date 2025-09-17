'''
print("Hola Automation Tester")
#Actividad1
Nombre = "Matías"
Edad = 32
Altura = 1.70
Profesion_usuario = "Tester"
'''
'''
Puntuacion = int(input("ingrese una nota - (0-10):"))
if Puntuacion >= 9:
    print("Excelente")
elif Puntuacion >= 7:
    print("Muy Bien")
else:
    print("desaprobado")

#Actividad2
#Escribe un pequeño script que utilice un bucle para mostrar los primeros 10 números pares.

range(10)
range(1, 11)
range(2, 11, 2)

for i in range(0,11):
    print(i)

for i in range(10):
    if i == 5:
        break

print ("-----------------")
'''
'''
i = 1
while i <= 5:
    print(i)
    i = i + 1 
'''
'''
#Listas
mi_lista = ['Argentina', 200, True]
             #0 , 1 , 2
             
mi_lista.append(5000)
mi_lista.insert(1,"Paises Bajos")
mi_lista.remove(1,"Matías")
print(mi_lista)

for i  in mi_lista:
    print(i)
'''
'''
#Tuplas
mi_tupla = ("Celeste", 200, "Rojo") #INMUTABLE

print(mi_tupla)
'''
'''
#dicc

persona = {
    "nombre" : "Jaime",
    "apellido": "Desconocido",
    "edad": 34
}
'''
'''
print(persona.keys())
print(persona.values())
print(persona.items())
'''

#FUNCIONES
'''
def saludo(nombre):
    print(f"Hola {nombre}")

saludo("Nati")
saludo("Raul")
'''
'''
def saludo(nombre):
    return f'Hola{nombre}'

saludo("Natalia")
'''

'''
#MODULARIZAR

def sumar(a, b):
    return a + b

def calculadora_simple(operacion, a, b):
    if operacion == "sumar":
        return sumar(a,b)
    else:
        return"Operación no valida"
    
print(calculadora_simple("sumar",2500,1))

try:
    resultado = 10 / 0
except ZeroDivisionError:
    print(f"Error: No se puede dividir entre 0")

try:
    resultado = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")

try:
    numero = int("abc")
except ValueError as e:
    print(f"Error: {e}")


try:
    numero = int("123")
except ValueError as e:
    print(f"Error: {e}") 

'''
print ("-----------------")

persona = {
    "nombre" : "Jaime",
    "edad": 34
}
try:
    print(persona["documento"])
except KeyError as e:
    print("La clave no existe")

try:
    print(persona["nombre"])
except KeyError as e:
    print("La clave no existe")