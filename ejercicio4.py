nombre = input("nombre del producto:")
precio = float(input("precio s/:"))
categoría = input("categoría (tecnología/ropa/alimentos): ")

if categoría == "tecnología":
    if precio >1000:
        print("producto flujo-impuesto alto")
    else:
        print("producto basico- impuesto medio") 
        
elif categoría == "alimentos":
    print("producto esencial - impuesto bajo")
    
elif categoría == "ropa":
    if precio >200:
        print   ("ropa de lujo")
    else:
         print("ropa básica")  
           
else:
         print("categoría no válida")   
          
#ejecutar programa
menu()