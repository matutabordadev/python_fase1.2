nombre = input("Hola bienvenido, ¿cual es su nombre?")
print("Hola", nombre, ", buen dia")
edad = input("Digame su edad porfavor")
edad_numero = int(edad)
while edad_numero < 0 or edad_numero > 120:
    print("Edad Invalida")
    edad = input("Digame su edad porfavor")
    edad_numero = int(edad)
print("Tenes", edad, ", el proximo año cumpliras", edad_numero +1)
if edad_numero < 13:
    print(nombre, "tienes acceso denegado")
elif edad_numero < 18:
    print(nombre, "tienes acceso limitado")
else:
    print(nombre, "tienes acceso permitido")
