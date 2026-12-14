
while True:

    print("========= MENU PRINCIPAL =========")
    print("1. Copias por genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. Actualizar precio de album")
    print("4. Agregar album")
    print("5. Eliminar album")
    print("6. Salir")
    print("==================================")

    opcion = input("Seleccione una opcion: ")

    
    if opcion == "1":
        genero = input("Ingrese el genero musical: ")
        contador = 0

        for album in albumes:
            if album["genero"].lower() == genero.lower():
                print(album["nombre"], "- $", album["precio"])
                contador += 1

        print("Cantidad de albumes:", contador)

    elif opcion == "2":
        minimo = int(input("Ingrese el precio minimo: "))
        maximo = int(input("Ingrese el precio maximo: "))

        for album in albumes:
            if minimo <= album["precio"] <= maximo:
                print(album["nombre"], "- $", album["precio"])

    elif opcion == "3":
        nombre = input("Ingrese el nombre del album: ")
        encontrado = False

        for album in albumes:
            if album["nombre"].lower() == nombre.lower():
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
                album["precio"] = nuevo_precio
                print("Precio actualizado correctamente")
                encontrado = True
                break












