nota =float(input("ingresa tu nota(0-20):"))
asistencia = float(input("ingresa tu asistencia(%):"))

if nota >= 18 and asistencia >= 70:
  print("aporbado")
  if nota> 17 and asistencia == 100:
      print("mención especial")
if not (nota >= 18 and asistencia >= 70):
    print("desaprobado")
    
