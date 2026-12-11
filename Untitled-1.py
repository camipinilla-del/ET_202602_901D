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
    for codigo, datos_equipo in equipos.items():
        if datos[2].strip().lower()==area_buscada:
            if codigo in catalogo:
                total_unidades+catalogo[codigo][1]
    print(f"El total de equipos disponibes es: {total_unidades}")

def busqueda_precio(equipos, catalogo, p_min, p_max):
    resultados=[]
    for codigo, datos_cat in catalogo.items():
        precio=datos_cat[0]
        unidades=datos_cat[1]
        if p_min<=precio<=p_max and unidades !=0:
            if codigo in unidades:
                nombre=unidades[codigo][0]
                resultados.append(f"{nombre} {codigo}")
    if not resultados:
        print("No hay unidades en ese rango de precio")
    else: 
        resultados.sort(key=lambda item:item.split("--", 1)[0].lower())
        print(f"Las unidades encontradas son: {resultados}")

def buscar_codigo(catalogo, codigo):
    codigo_buscado=codigo.strip().lower()
    for clave in catalogo:
        if clave.strip().lower()==codigo_buscado:
            return True
        return False
    
def obtener_clave_existente(diccionario, codigo):
    codigo_buscado=codigo.strip().lower()
    for clave in diccionario:
        if clave.strip().lower()==codigo_buscado:
            return clave
        return None

def actualizar_precio(catalogo, codigo, nuevo_precio):
    if not buscar_codigo(catalogo, codigo):
        return False
    clave_real=_obtener_clave_existente (catalogo, codigo)
    catalogo[clave_real][0]=nuevo_precio 
    return True 

def validar_texto_no_vacio(valor):
    return isinstance(valor,str) and len(valor.strip())>0

def validar_codigo(valor, unidades, catalogo):
    if not validar_texto_no_vacio(valor):
        return False
    if buscar_codigo(unidades, valor) or buscar_codigo(catalogo, valor):
        return False 
    return True 

def validar_entero_positivo(valor):
    return type(valor) is int and valor>0

def validar_mantencion(valor):
    return isinstance(valor, str) and valor.strip().lower() in ("s", "n")

def validar_equipos(valor): 
    return type(valor) is int and valor>=0

def eliminar_equipo(equipos, catalogo, codigo):
    if not buscar_codigo and not buscar_codigo(equipos, codigo):
        return False
    if clave_cat is not None:
        del catalogo[clave_cat]
    if clave_alb is not None:
        del equipos[clave_alb]
        return True

def agregar_equipo(
    codigo,
    nombre,
    area, 
    marca, 
    clasificacion,
    validar_mantencion,
    proveedor,
    costo_revision,
    total_unidades,
    ):
    codigo_limpio=codigo.strip().upper()
    if buscar_codigo (equipos, codigo_limpio) or buscar_codigo (catalogo, codigo_limpio):
        return False

    equipos=[codigo_limpio]=[
        codigo.strip(),
        nombre.strip(),
        area.strip(),
        marca.strip(),
        clasificacion.strip()
        validar_mantencion.strip()
        proveedor.strip(),
        costo_revision.strip(),
        unidades_disponibles,
    ]
    catalogo=[codigo_limpio]=[precio_equipos]
    return True

while True:
        mostrar_menu()
        opcion=leer_opcion()
        if opcion==1:
            area=input("Ingrese el area a consultar: ")
        unidades_area(equipos, catalogo, area)
        if opcion==2:
            while True:
                try:
                    p_min=int(input("Ingrese precio minimo:"))
                    p_max=int(input("Ingrese precio maximo:"))
                break
                except ValueError:
                print("Ingresa valores enteros por favor")
            if p_min < 0 or p_max < 0 or p_min > p_max:
                print("El rango ingresado no es valido")
            else: 
                busqueda_precio(equipos, catalogo, p_min, p_max)
        if opcion==3:
            while True:
                codigo=input("Ingrese el codigo del equipo:")
                nuevo_precio=_leer_entero(
                    "Ingrese un nuevo precio:", "Debe ingresar un valor entero positivo",
                )
                if not validar_entero_positivo(nuevo_precio):
                    print("Los valores ajustados no corresponden a un formato valido, por favor, intenta con numeros enteros positivos")
                else:
                    actualizado=actualizar_precio(catalogo, codigo, nuevo_precio)
                    if actualizado:
                        print("Precio actualizado")
                    else:
                        print("El codigo no existe")
                repetir=input("¿Deseas actualizar otro precio (s/n)?").strip().lower()
                while repetir not in ("s", "n"):
                    print("Debes ingresar s o n por favor")
                    repetir=input("¿Deseas actualizar otro precio?")
                    if repetir=="n":
                        break

        if opcion==4:
            codigo=input("Ingresa el codigo del equipo:")
            nombre=input("Ingresa el nombre del equipo:")
            area=input("Ingresa el area:")
            marca=input("Ingresa la marca del equipo:")
            clasificacion=input("Ingresa la clasificacion:")
            validar_mantencion=input("Requiere calibracion? s/n")
            proveedor=input("Ingrese el proveedor")
            costo_revision=input("Ingrese costo de revision")
            total_unidades=input("Ingrese unidades disponibles")
        elif opcion==5:
            codigo=input("Ingresa el codigo del equipo a eliminar:")
            eliminado=eliminar_equipo(equipos, catalogo, codigo)
            if eliminado:
                print("Equipo eliminado")
            else:
                print("Codigo no existente")
        elif opcion==6: 
                print("Programa finalizado")
                
        def main():
        equipos={

         }
        catalogo={
        }
        if __name__ "__main__":
        main()