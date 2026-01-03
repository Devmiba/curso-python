# Python 3.9.5 (default, May 11 2021, 07:48:02)
# [GCC 10.3.0] on linux
# Type "help", "copyright", "credits" or "license" for more information.
# print("Hello, World!")

# nombre = "Maria Isabel"
# print(nombre)

# edad = "18"
# print(edad)

# carrera = "medicina"
# print(carrera)

# carrera = "aph"
# print(carrera)

# pet = "gato"
# print(pet)

# pet_name = "ayla"
# print(type(pet_name))

# print(f"Hola, soy {nombre}, tengo {edad} años, quiero estudiar {carrera} y tengo un {pet}, {pet_name}")

nombre = input("Hola, ¿cómo te llamas?")
print(f"Hola,{nombre}, lindo nombre")

edad = input("cuantos años tienes?")
edad = int(edad)
print(f"Hace 10 años tenias {edad - 10}")

ciudad,pais = input("Qué ciudad y país te gustaría conocer?").split()
print(f"{pais}-{ciudad}, seran tu lugar de destino")