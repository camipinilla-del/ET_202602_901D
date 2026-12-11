def mostrar_menu(): 
    print("==Menu principal==")
    print("1. Unidades por area")
    print("2. Busqueda de equipos por rango de precios")
    print("3. Actualizar precio de un equipo")
    print("4. Agregar un equipo")
    print("5. Eliminar equipo")
    print("6. Salir")
    print("==================")

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingresa una opcion del 1 al 6:  "))
            if 1 <=opcion<=6:
                return opcion
            print("Debes ingresar una elección válida")
        except ValueError:
            print("Por favor, selecciona una opcion válida")
def unidades_area(equipos, mantenimiento, area):
    area_buscada=area.strip().lower()
    total_unidades=0 
    
def actualizar_precio(mantenimiento, codigo, nuevo_precio):
    if not buscar_codigo(mantenimiento, codigo)
    return False
clave_real=_obtener_clave_existente (mantenimiento, codigo)
mantenimiento[clave_real][0]=nuevo_precio 
return True 

def agregar_equipo(
        codigo,
        nombre,
        area, 
        marca, 
        clasificacion,
        requiere_calibracion,
        proveedor,
        costo_revision,
        total_unidades,
):
    




