from datetime import datetime

año_nacimiento = int(input("año de nacimiento: "))
año_actual = datetime.now().year

#verificar año bisiesto
if (año_nacimiento %4 == 0 and año_nacimiento %100 != 0) or (año_nacimiento %400 == 0):
    print(f"{año_nacimiento} es un año bisiesto.")
else:
    print(f"{año_nacimiento} no es un año bisiesto.")
#calcular edad
edad = año_actual - año_nacimiento
print("edad:", edad)    

if edad >= 18:
    print("mayor de edad")
else:
    print("menor de edad")