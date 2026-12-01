name ="" 
description = "" 
barcode = "" 
brand = ""
model = "" 
cost= 0 
discount= 0

while True: 
    print("Bienvenido al sistema de registro de artículos")
    print("---------MENÚ PRINCIPAL---------")
    print("1. Registrar artículo")
    print("2. Ver información del artículo")
    print("3. Borrar información del artículo")
    print ("4. Modificar información del artículo")
    print("5. Salir")
    print("---------------------------------")
    opcion = int(input("Selecciona una opción: "))

    match opcion:#Aquí inicia el match, que es una validación de caso
    
        case 1:
            name.append(input("Ingresa tu nombre: "))
            description.append(input("Ingresa tu descripción: "))
            barcode.append(int(input("Ingresa tu código de barras: ")))
            brand.append(input("Ingresa tu marca: "))
            model.append(input("Ingresa tu modelo: "))
            cost.append(float(input("Ingresa tu costo: ")))
            discount.append(float(input("Ingresa tu descuento: ")))
            print("Artículo registrado exitosamente, con el ID: " + str(len(name)- 1))
            
        case 2:
            print("Lista de artículos registrados:")
            for i in range(len(name)):
                print("La variable de control vale: ", i)
                print("Id:-", i," Con el nombre: ", name[i]," Con la descripción: ", description[i]," Con el código de barras de: ", barcode[i]," Con la marca: ", brand[i]," Con el modelo: ", model[i]," Con el costo: ", cost[i]," Con el descuento: ", discount[i])

        case 3:
            index = int(input("Ingresa el índice del artículo a borrar (empezando desde 0): "))
            
        case 4:
          print("Lista de artículos registrados:")
        case 5:
            print("Saliendo del sistema...")
            break
        case _:
            print("Opción no válida. Por favor, selecciona una opción correcta.")