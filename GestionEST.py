import json
estudiantes = {}

# ── UTILIDAD ──────────────────────────────────────────────────────────────────
def pedir_entero(mensaje):
    try:
        return int(input(mensaje))
    except ValueError:
        print("Error: Debes ingresar un numero entero.")
        return None
    
def pedir_str(texto):
    try:
        return str(input(texto))
    except ValueError:
        print("Error: Debes ingresar solo texto")
        return None
    
def pedir_clave(estudiantes):
    print("Claves disponibles:", list(estudiantes.keys()))
    clave = pedir_entero("Ingrese la clave del registro: ")
    if clave is None:
        return None
    if clave not in estudiantes:
        print("Error: Clave no encontrada")
        return None
    return clave

# ── AGREGAR ───────────────────────────────────────────────────────────────────

def registrar_estudiantes(estudiantes):
    try:
        input_id = pedir_entero("Ingrese el id: ")
        if input_id is None: return
        input_nombre = pedir_str("Imgrese el nombre: ")
        if input_nombre is None: return
        input_edad = pedir_entero("Ingrese la edad: ")
        if input_edad is None: return
        input_curso_programa = pedir_str("Ingrese el curso o programa: ")
        if input_curso_programa is None: return
        input_estado = pedir_str("Ingrese el estado: ")
        if input_estado is None: return
        
        nueva_clave = max(estudiantes.keys()) +1 if estudiantes else 1
        estudiantes[nueva_clave] = {
            "id": input_id,
            "nombre": input_nombre,
            "edad": input_edad,
            "curso o programa": input_curso_programa,
            "estado": input_estado 
        }

        print("Registro agregado: ", estudiantes[nueva_clave])
    except Exception as e:
        print(f"Error inesperado al agregar: {e}")

# ── ELIMINAR ──────────────────────────────────────────────────────────────────

def eliminar_estudiantes(estudiantes):
    clave = pedir_clave(estudiantes)
    if clave is None: return

    while True:
        print("\n1. Eliminar id")
        print("2. Eliminar nombre")
        print("3. Elimnar edad")
        print("4. Eliminar curso o programa")
        print("5. Eliminar estado")
        print("5. Volver al menu anterior")

        sub_opcion = pedir_entero("Elige una opcion: ")
        if sub_opcion is None: continue

        campos = {1: "id", 2: "nombre", 3:"edad", 4: "curso o programa", 5: "estado"}
        if sub_opcion in campos:
            campo = campos[sub_opcion]
            if campo in estudiantes[clave]:
                del estudiantes[clave][campo]
                print(f"Campo {campo} eliminado del registro {clave}.")
            else:
                print(f"Error: El campo {campo} no existe en ese registro.")
        elif sub_opcion == 5:
            break
        else:
            print("Opcion invalida")

def eliminar_todo(estudiantes):
    estudiantes.clear()
    print("Estudiante eliminado: ", estudiantes)

def eliminar_registro(estudiantes):
    clave = pedir_clave(estudiantes)
    if clave is None: return
    del estudiantes[clave]
    print(f"Regsitro {clave} eliminado.")

def eliminar(estudiantes):
    while True:
        print("\n1. Eliminar estudiante completo")
        print("2. Eliminar un estudiante por clave")
        print("3. Eliminar un campo de un estudiante")
        print("4: Volver al menu principal")

        sub_opcion = pedir_entero("Elige una opcion: ")
        if sub_opcion is None: continue

        if sub_opcion == 1: eliminar_todo(estudiantes)
        elif sub_opcion == 2: eliminar_registro(estudiantes)
        elif sub_opcion == 3: eliminar_estudiantes(estudiantes)
        elif sub_opcion == 4: break
        else: print("Opcion invalida")

# ── ACTUALIZAR ────────────────────────────────────────────────────────────────

def actualizar_estudiantes(estudiantes):
    clave = pedir_clave(estudiantes)
    if clave is None: return

    while True:
        print("\n.1 Actualizar id")
        print("2. Actualizar nombre")
        print("3. Actualizar edad")
        print("4. Actualizar curso o programa")
        print("5. Actualizar estado")
        print("6. Volver al menu principal")

        sub_opcion = pedir_entero("Elige una opcion: ")
        if sub_opcion is None: continue

        if sub_opcion == 1:
            nuevo_id = pedir_entero("Nuevo id: ")
            if nuevo_id is None: continue
            estudiantes[clave]["id"] = nuevo_id
            print("Id actualizado.")
        
        elif sub_opcion == 2:
            nuevo_nombre = pedir_str("Nuevo nombre: ")
            if nuevo_nombre is None: continue
            estudiantes[clave]["nombre"] = nuevo_nombre
            print("Nombre actualizado")

        elif sub_opcion == 3:
            nueva_edad = pedir_entero("Nueva edad: ")
            if nueva_edad is None: continue
            estudiantes[clave]["edad"] = nueva_edad
            print("edad actualizada")

        elif sub_opcion == 4:
            nuevo_cuso_o_programa = pedir_str("Nuevo curso o programa: ")
            if nuevo_cuso_o_programa is None: continue
            estudiantes[clave]["curso o programa"] =  nuevo_cuso_o_programa
            print("Curso o programa actualizado")

        elif sub_opcion == 5:
            nuevo_estado = pedir_str("Nuevo estado: ")
            if nuevo_estado is None: continue
            estudiantes[clave]["estado"] = nuevo_estado
            print("Estado actualizado") 
        
        elif sub_opcion == 6:
            break

        else:
            print("Opcion invalida.")

# ── MOSTRAR ───────────────────────────────────────────────────────────────────
    
def mostrar_estudiantes(estudiantes):
    try:
        if estudiantes:
            print("\n{:<6} {:<6} {:<12} {:<12} {:<5}".format(
                "Clave", "ID", "Nombre", "Edad", "Curso o programa", "Estado"))
            print("-" * 45)
            for clave, datos in estudiantes.items():
                print("{:<6} {:<6} {:<12} {:<12} {:<5}".format(
                    clave,
                    datos.get("id", "N/A"),
                    datos.get("nombre",   "N/A"),
                    datos.get("edad", "N/A"),
                    datos.get("curso o programa",     "N/A"),
                    datos.get("estado", "N/A")
                ))
        else:
            print("Estudiantes esta vacio.")
    except Exception as e:
        print(f"Error inesperado al mostrar los datos: {e}")

# ── MENÚ PRINCIPAL ────────────────────────────────────────────────────────────
    
def menu():
    salir = False
    while not salir:
        print("\n1. Registrar estudiante")
        print("2. Eliminar estudiante") 
        print("3. Actualizar estudiante")
        print("4. Mostrar estudiantes")
        print("5. Buscar estudiante por id")
        print("6. salir")

        opcion = pedir_entero("Ingrese una opcion: ")
        if opcion is None: continue

        if opcion == 1: registrar_estudiantes(estudiantes)
        if opcion == 2: eliminar(estudiantes)
        if opcion == 3: actualizar_estudiantes(estudiantes)
        if opcion == 4: mostrar_estudiantes(estudiantes)
        if opcion == 5: 
            print("Saliendo del programa...")
            salir = True

menu()
    


guardo = json.dumps(estudiantes)
print(guardo)

