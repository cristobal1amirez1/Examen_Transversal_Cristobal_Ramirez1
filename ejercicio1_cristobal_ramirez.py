def mostrar_menu():
    print("==== MENÚ PRINCIPAL ====")
    print("1. Unidades por categoría. ")
    print("2. Búsqueda de herramientas por rango de precio. ")
    print("3. Actualizar precio de herramienta. ")
    print("4. Agregar herramienta. ")
    print("5. Eliminar herramienta. ")
    print("6. Salir. ")
    print("========================")

def leer_opc():
    while True:
        try:
            opc = int(input("Seleccione una opción: "))
            if opc >= 1 and opc <=6:
                return opc
        except ValueError:
            print("Error: debe ingresar un número entero positivo como opción. ")

def unidades_categoria(dic_herramientas, dic_bodega, categoria):
   total_categoria = 0
   codigo = list(dic_herramientas)
   for i in range(len(codigo)):
        cod = codigo[i]
        if dic_herramientas[cod][1].lower() == categoria.lower():
            total_categoria += dic_bodega[cod][1]
        
   print(f"El total de unidades disponibles es: {total_categoria}")

def busqueda_precio(dic_herramientas, dic_bodega, p_min, p_max):
    lista = []
    claves = list(dic_bodega)
    for i in range(len(claves)):
        cod = claves[i]
        if p_min <= dic_bodega[cod][0] <= p_max and dic_bodega[cod][1] != 0:
            lista.append(dic_herramientas[cod][0] + "--" + cod)
        
    if len(lista) == 0:
        print("No hay herramientas en ese rango de precios. ")
    else:
        lista.sort()
        for i in range(len(lista)):
            print(lista[i])
            


            
def buscar_codigo(dic_herramientas):
    buscar = input("Ingrese código a buscar: ")

    


           

            


opc = 0
dic_herramientas = {"H001": ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
                    "H002": ['Martillo carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
                    "H003": ['Sierra circular', 'electrica', 'sierra', 'deWalt', 'USA', True,],
                    "H004": ['Nivel laser', 'medicion', 'nivel', 'leica', 'Suiza', True,],
                    "H005": ['Juego llaves', 'manual', 'llave', 'tramontina', 'Brasil', False],
                    "H006": ['Lijadora orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]}
dic_bodega = {"H001": [89990, 8],
              "H002": [12990, 15],
              "H003": [149990, 3],
              "H004": [199990, 0],
              "H005": [34990, 6],
              "H006": [79990, 4]}
              
while opc != 6:
    mostrar_menu()
    opc = leer_opc()

    if opc == 1:
        categoria = input("Ingrese categoría a buscar: ").strip().lower()
        unidades_categoria(dic_herramientas, dic_bodega, categoria)
    elif opc == 2:
        try:
            p_min = int(input("Ingrese precio minimo: "))
            p_max = int(input("Ingrese precio máximo: "))
        except ValueError:
            print("Error: debe ingresar un número entero como valor. ")
        busqueda_precio(dic_herramientas, dic_bodega, p_min, p_max)
    
    elif opc == 6:
        print("Programa finalizado. ")
        break
