Administrador de Contactos
Este programa en Python permite gestionar contactos mediante una consola, cumpliendo con los requisitos de validación y persistencia.
 
Funcionalidades incluidas
Gestión en memoria: Los datos se manejan como una lista de diccionarios.
Persistencia: Uso de un archivo plano (directorio.txt) con el carácter pipe (|) como separador.
Validación de identidad: Obliga al formato de nombre/apellido para personas y denominación para entidades.
Control de duplicados: El sistema evita que se repitan identificadores únicos en la lista.
Validación de teléfonos: Permite el uso del signo + para códigos de país.
Restricción de longitud: Valida que los números tengan una longitud razonable (9 a 12 dígitos).
Obligatoriedad de contacto: Asegura que se ingrese al menos un teléfono válido de los tres posibles.

Módulos del sistema
cargar_directorio: Carga los datos desde el archivo TXT a la memoria.
guardar_directorio: Serializa y guarda los cambios en el archivo plano.
agregar_registro: Solicita datos y aplica todas las validaciones de formato y unicidad.
buscar_registro: Localiza contactos por su clave de búsqueda (Identificador Único).
ejecutar_app: Función principal que gestiona el menú de opciones.

Instrucciones de ejecución
Descargar los archivos code_directorio_v1.py y directorio.txt.
Ejecutar con Python 3.
Al finalizar el uso, seleccionar la opción para guardar y salir para guardar los datos en el archivo físico.
