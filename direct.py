import os
import msvcrt
import time


d = {1 :'\x1b[31m', #rojo
     2 :'\x1b[32m', #verde
     3 :'\x1b[33m', #amarillo
     4 :'\x1b[34m', #azul
     5 :'\x1b[35m', #morado
     6 :'\x1b[36m', #cian
     7 :'\x1b[37m', #blanco
     0 :'\x1b[0m'   #default
     }

def dgborrarPantalla(): #Definimos la función estableciendo el nombre que queramos
    if os.name == "posix":
        os.system ("clear")
    elif os.name == "ce" or os.name == "nt" or os.name == "dos":
        os.system ("cls")

def dgpause(prompt='\n\tOprima cualquier tecla para continuar ...', ver=0,lds=0):
    """
    Esta funcion simula la instruccion os.system('pause'). 

    Parametros:
    prompt: msg que se presenta para esperar que el usuario oprima una tecla
    
    Salida:
    str: tecla oprimida en formato Unicode
    """
    if lds: print("="*ancho)
    print(prompt,end='')
    c=msvcrt.getwch()
    if ver: print(f'{c}')
    return  c

def cargar_directorio(archivo):
    """Carga los registros del archivo TXT y los devuelve como una lista de diccionarios."""
    directorio = []
    if os.path.exists(archivo):
        with open(archivo, 'r', encoding='utf-8') as f:
            for linea in f:
                linea = linea.strip()
                if linea:
                    tipo, clave, direccion, tel_residencial, tel_trabajo, tel_movil = linea.split(delimitador)
                    registro = {
                        'TIPO': tipo,
                        'clave': clave,
                        'direccion': direccion,
                        'tel_residencial': tel_residencial,
                        'tel_trabajo': tel_trabajo,
                        'tel_movil': tel_movil
                    }
                    directorio.append(registro)
    return directorio

def guardar_directorio(archivo, directorio):
    """Guarda los registros en el archivo TXT, ordenados y sin duplicados."""
    # Eliminar duplicados
    registros_unicos = []
    claves_vistas = set()
    for registro in directorio:
        clave = registro['clave'].upper()
        if clave not in claves_vistas:
            claves_vistas.add(clave)
            registros_unicos.append(registro)
    
    # Ordenar registros
    registros_ordenados = sorted(registros_unicos, key=lambda x: x['clave'].upper())
    
    # Guardar en archivo
    with open(archivo, 'w', encoding='utf-8') as f:
        for registro in registros_ordenados:
            linea = f"{registro['TIPO']}|{registro['clave']}|{registro['direccion']}|{registro['tel_residencial']}|{registro['tel_trabajo']}|{registro['tel_movil']}\n"
            f.write(linea)

def validar_telefonos(tel_residencial, tel_trabajo, tel_movil):
    """Valida que al menos un número con solo dígitos sea ingresado, que tenga de 9 a 11 dígitos con opción de + al inicio."""
    telefonos=[tel_residencial.strip(), tel_trabajo.strip(), tel_movil.strip()]
    telefonos_validos=[t for t in telefonos if t!=""]
    if not telefonos_validos:
        return False
    
    valido=False
    for t in telefonos_validos:
        numero=t
        if numero.startswith('+'):
            numero=numero[1:] 
        if not numero.isdigit():
            return False
        if len(numero) < 9 or len(numero) > 12:
            return False
        valido=True
    return valido 

def agregar_registro(directorio, tipo, clave, direccion, tel_residencial, tel_trabajo, tel_movil):
    """Agrega un nuevo registro al directorio."""
    tipo = tipo.strip().upper()
    clave = clave.strip().upper()

    if tipo not in ('P', 'E'):
        print("Error. Tipo inválido.\n Use 'P' para Persona o 'E' para Entidad.")
        return directorio
    
    if tipo=="P":
        if ',' not in clave or clave.startswith(',') or clave.endswith(','):
            print("Error. Debe ser 'APELLIDO,NOMBRE'.")
            return directorio
    elif tipo=="E":
        if clave=="":
            print("Error. La denominación no puede estar vacía.")
            return directorio
        
    for registro in directorio:
        if registro["clave"].strip().upper()==clave:
            print("Error. Ya existe esa clave en el directorio.")
            return directorio
    
    if not validar_telefonos(tel_residencial, tel_trabajo, tel_movil):
        print("\nError. Ingresar al menos un número válido.\n \n --------->     Intente de nuevo")
        return directorio
          
    registro = {
        'TIPO': tipo.upper(),
        'clave': clave.upper(),
        'direccion': direccion,
        'tel_residencial': tel_residencial,
        'tel_trabajo': tel_trabajo,
        'tel_movil': tel_movil
    }
    directorio.append(registro)
    print("\n Registro agregado exitosamente.")
    return directorio

def buscar_registro(directorio, clave,tipodebusqueda=0):
    """Busca un registro por clave (APELLIDO,NOMBRE o DENOMINACION)."""
    clave = clave.upper()
    if tipodebusqueda==0:
        resultados = [registro for registro in directorio if clave in registro['clave'].upper()]
    else:
        resultados = [registro for registro in directorio if registro['clave'].upper()==clave]
    return resultados

def mostrar_registro(registro):
    """Muestra los detalles de un registro."""
    print(f"\t{d[3]}Tipo".ljust(22,".")+ ": " + d[0] + registro['TIPO'])
    print(f"\t{d[3]}Clave".ljust(22,".")+ ": " + d[0] + registro['clave'])
    print(f"\t{d[3]}Dirección".ljust(22,".")+ ": " + d[0] + registro['direccion'])
    print(f"\t{d[3]}Tel. Residencial".ljust(22,".")+ ": " + d[0] + registro['tel_residencial'])
    print(f"\t{d[3]}Tel. Trabajo".ljust(22,".")+ ": " + d[0] + registro['tel_trabajo'])
    print(f"\t{d[3]}Tel. Móvil".ljust(22,".")+ ": " + d[0] + registro['tel_movil'])

def modificar_registro(directorio, clave):
    """Modifica un registro existente.""" 
    clave = clave.strip().upper()
    resultados = [registro for registro in directorio if clave in registro['clave'].upper()]

    if not resultados:
        print("Registro no encontrado.")
        return directorio
    
    if len(resultados) > 1:
        print("Se encontraron varios registros:")
        for i, r in enumerate(resultados, start=1):
            print(f"{i}. {r['clave']}")
        opción = input('Seleccione el número del registro a modificar: ')
        try: 
            registro=resultados[int(opción)-1] 
        except:
            print("Selección inválida.")
            return directorio
    else:
        registro=resultados[0]
    
    print("Registro encontrado. Ingrese los nuevos datos (deje en blanco para no modificar): ")

    nuevo_tipo=input(f"Tipo [{registro['TIPO']}]: ").strip().upper()
    if nuevo_tipo and nuevo_tipo not in ('P', 'E'):
        print ("Tipo inválido. No se modificó.")
        return directorio
            
    nueva_clave=input(f"Clave [{registro['clave']}]: ").strip().upper()
    if nueva_clave and nueva_clave != registro['clave'].upper():
        for r in directorio:
            if r['clave'].upper() == nueva_clave:
                    print("Error. Esa clave ya existe. ")
                    return directorio

    nueva_direccion=input(f"Dirección [{registro['direccion']}]: ").strip()
    nuevo_tel_residencial=input(f"Tel. Residencial [{registro['tel_residencial']}]: ").strip()
    nuevo_tel_trabajo=input(f"Tel. Trabajo [{registro['tel_trabajo']}]: ").strip()
    nuevo_tel_movil=input(f"Tel. Móvil [{registro['tel_movil']}]: ").strip()

    if not validar_telefonos(
        nuevo_tel_residencial or registro['tel_residencial'],
        nuevo_tel_trabajo or registro['tel_trabajo'],
        nuevo_tel_movil or registro['tel_movil']
   ):
        print("Error. Ingresar al menos un número válido.")
        return directorio
            
    if nuevo_tipo:
        registro['TIPO'] = nuevo_tipo
    if nueva_clave:
        registro['clave'] = nueva_clave
    if nueva_direccion:
        registro['direccion'] = nueva_direccion
    if nuevo_tel_residencial:
        registro['tel_residencial'] = nuevo_tel_residencial
    if nuevo_tel_trabajo:
        registro['tel_trabajo'] = nuevo_tel_trabajo
    if nuevo_tel_movil:
        registro['tel_movil'] = nuevo_tel_movil

    print("Registro modificado exitosamente.")
    return directorio

def eliminar_registro(directorio, clave):
    """Elimina un registro del directorio."""
    clave = clave.strip().upper()
    resultados=[registro for registro in directorio if clave in registro['clave'].upper()]

    if not resultados:
        print("Registro no encontrado.")
        return directorio
    
    if len(resultados)>1:
        print("Se encontraron varios registros:")
        for i, r in enumerate(resultados, start=1):
            print(f"{i}. {r['clave']}")
        opción = input('Seleccione el número del registro a eliminar: ')
        try: 
            registro=resultados[int(opción)-1] 
        except:
            print("Selección inválida.")
            return directorio
    else:
        registro=resultados[0]
    
    confirmación=input(f"¿Está seguro que desea eliminar el registro {registro['clave']}? (S/N): ").strip().upper()
    if confirmación=='S':
        directorio.remove(registro)
        print("Registro eliminado exitosamente.")
    else:
        print("Eliminación cancelada.")
    return directorio 

def menu():
        """
        Muestra el menú de opciones del directorio.
        """
        dgborrarPantalla()
        print(f'='*ancho)
        print(f"""{ndirectorio:=^{ancho}}{d[3]}
\t1. Agregar registro
\t2. Buscar registro
\t3. Mostrar todos los registros
\t4. Modificar registro
\t5. Eliminar registro
\t6. Guardar y salir{d[0]}""")
        print(f'='*ancho)

def implin():
    print("+",end="")
    print(f"{ndirectorio:=^135}",end="")
    print("+")

def implin2():
    print("+",end="")
    print(f"-"*135,end="")
    print("+")

def imprimirheader():
    implin()
    linea = f'{d[3]}|  N°  | T |' + 'clave'.center(30) +'|' + "Direccion".center(51) + '|' + "Telf. Resd.".center(13) + '|' + "Telf. Trab.".center(13)  + '|' + "Telf. Cel.".center(13) + '|' + d[0]
    print(linea)
    implin2()

def imprimirdetalle(nreg,registro):
    return f"{d[3]}|{str(nreg).rjust(6)}|{registro['TIPO'].center(3)}|{registro['clave'].ljust(30)}|{registro['direccion'][:51].ljust(51)}|{registro['tel_residencial'].center(13)}|{registro['tel_trabajo'].center(13)}|{registro['tel_movil'].center(13)}|{d[0]}"

def main():
    archivo = arc_directorio 
    directorio = cargar_directorio(archivo)

    pauz=""
    while True:
            
        menu()
        if len(pauz)>0 and pauz in '12340':
            opcion=pauz
            print(f'\n\t{d[4]}Ingrese una opción: {d[0]}{opcion}')
        else:
            opcion = input(f'\n\t{d[4]}Ingrese una opción: {d[0]}')

        dgborrarPantalla()
        if opcion == '1':
            
            tipo = input(f"\n\t{d[3]}Tipo (P para Persona, E para Entidad): {d[0]}").upper()
            if tipo not in ('P', 'E'):
                print(f"\n\t{d[2]}Tipo no válido. Use 'P' o 'E'.{d[0]}")
                time.sleep(2)
                continue
            clave = input(f"\n\t{d[3]}Clave (APELLIDO,NOMBRE para Persona, DENOMINACION para Entidad): {d[0]}")
            direccion = input(f"\n\t{d[3]}Dirección: {d[0]}")
            tel_residencial = input(f"\n\t{d[3]}Tel. Residencial: {d[0]}")
            tel_trabajo = input(f"\n\t{d[3]}Tel. Trabajo: {d[0]}")
            tel_movil = input(f"\n\t{d[3]}Tel. Móvil: {d[0]}")
            directorio = agregar_registro(directorio, tipo, clave, direccion, tel_residencial, tel_trabajo, tel_movil)
            #print("Registro agregado.") Lo agregué dentro de la función agregar_registro
        
        elif opcion == '2':
            
            clave = input(f"\n\t{d[3]}Ingrese la clave a buscar (APELLIDO,NOMBRE o DENOMINACION):{d[0]} ")
            resultados = buscar_registro(directorio, clave)
            if resultados:
                if len(resultados)==1:
                    dgborrarPantalla()
                    print(f'{ndirectorio:=^{ancho}}')
                    for registro in resultados:
                        mostrar_registro(registro)
                else:
                    imprimirheader()
                    nreg=0
                    for registro in sorted(resultados, key=lambda x: x['clave'].upper()):
                        nreg+=1
                        print(imprimirdetalle(nreg,registro)) #mostrar_registro(registro)
                        implin2()
            else:
                print(f'\n\t{d[1]}No se encontraron registros.{d[0]}')
        
        elif opcion == '3':
            if directorio:
                imprimirheader()
                nreg=0
                for registro in sorted(directorio, key=lambda x: x['clave'].upper()):
                    nreg+=1
                    linea = imprimirdetalle(nreg,registro)
                    print(linea) #mostrar_registro(registro)
                    implin2()
                #print(len(directorio))
            else:
                print(f'\n\t{d[1]}El directorio está vacío.{d[0]}')
        
        elif opcion == '4':
            clave=input('Ingrese la clave del registro a modificar: \n \n (APELLIDO,NOMBRE o DENOMINACION) ')
            directorio = modificar_registro(directorio, clave)  
        
        elif opcion == '5':
            clave=input('Ingrese la clave del registro a eliminar: \n \n (APELLIDO,NOMBRE o DENOMINACION) ')
            directorio = eliminar_registro(directorio, clave)   
        
        elif opcion == '6':
            guardar_directorio(archivo, directorio)
            slyt="\n"*10 + "\t"*5
            print(f'{slyt}{d[2]}Directorio guardado. ¡Hasta luego!{d[0]} ',end=" ")
            time.sleep(3)
            dgborrarPantalla()
            break
        
        
        else:
            print(f'\n\t{d[1]}Opción inválida. Intente de nuevo{d[0]}')  

        pauz=dgpause()

if __name__=='__main__':
    arc_directorio="directorio.txt"
    delimitador="|"
    ancho=80
    ndirectorio=" Directorio Telefónico FDP "
    main()