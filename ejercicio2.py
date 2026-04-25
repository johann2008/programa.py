usuario =input("usuario: ")
password =input("contraseña:")
rol =input("rol (admin/editor/visitante):")

if usuario == "admin" and password == "1234":
    if rol == "admin":
       print("acceso total")
    elif rol == "editor":
     print("acceso a edición")
    elif rol == "visitante":
        print("acceso básico")
    else:
         print ("rol no válido")
else:
    print("credenciales incorrectas")