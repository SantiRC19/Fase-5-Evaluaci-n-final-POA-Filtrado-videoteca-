#Nombre del estudiante: Santiago Romero Contreras
#Grupo: 213022_775
#Programa: Ingeniería Electrónica
#Código fuente: Autoría propia

# Problema 4: Filtrado y Conteo de Videoteca Digital - Fase 5


# Matriz peliculas Formato: [Título, Año de Lanzamiento, Calificación, Género]

MATRIZ_VIDEOTECA = [
    ["Dune: Parte dos", 2024, 8.6, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.4, "Drama"],
    ["Spider-Man: A través del Spider-Verso", 2023, 8.6, "Animación"],
    ["Capitán América: El primer vengador", 2011, 6.9, "Acción"],
    ["Top Gun: Maverick", 2022, 8.2, "Acción"],
    ["Parasite", 2019, 8.5, "Suspenso"],
    ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
    ["Avatar: El camino del agua", 2022, 7.6, "Ciencia Ficción"],
    ["IntensaMente 2", 2024, 8.0, "Animación"],
    ["El Paseo 7", 2023, 5.5, "Comedia"]
]

# Umbrales establecidos para el filtrado de la búsqueda
UMBRAL_CALIFICACION = 8.0
a_limite = 2022

# Variables de control para almacenar los resultados del procesamiento
total_titulos = 0
peliculas_aceptadas = []
confirmacion = ""


# DESARROLLO DE LOS MÓDULOS (FUNCIONES)


def contar_titulos_por_criterio(matriz_datos, umbral_calif, limite_a):
    """Cuenta los títulos que tienen una Calificación >= umbral Y un Año >= limite_a."""
    global peliculas_aceptadas
    contador = 0
    peliculas_aceptadas = []
    
    # Ciclo para recorrer fila por fila la matriz bidimensional
    for fila in matriz_datos:
        try:
            # Busqueda de las variables numéricas de la fila
            titulo = fila[0]
            a_lanzamiento = fila[1]
            calificacion = fila[2]
            genero = fila[3]
            
            # Evaluación de la lógica de negocio
            if calificacion >= umbral_calif and a_lanzamiento >= limite_a:
                contador += 1
                # Guardamos los datos de la película que cumple las condiciones
                peliculas_aceptadas.append(f"  - {titulo} ({a_lanzamiento}) | Calif: {calificacion} | Género: {genero}")
                
        except IndexError:
            print(":( Error: La fila analizada no contiene la estructura requerida por la matriz.")
        except TypeError:
            print(":( Error: Los campos numéricos de la fila poseen un tipo de datos inválido.")
            
    return contador


# EJECUCIÓN DEL PROGRAMA

print("╔══════════════════════════════════════╗")
print("║     SISTEMA DE FILTRADO - VIDEOTECA  ║")
print("╚══════════════════════════════════════╝")

# Catálogo inicial
print("\n Catálogo disponible en la videoteca:")
for fila in MATRIZ_VIDEOTECA:
    print(f"  * {fila[0]} ({fila[1]}) | Calif: {fila[2]} | Género: {fila[3]}")

print("──────────────────────────────────────────────────────────")

confirmacion = input("¿Desea realizar el filtrado de datos? (si/no): ").strip().lower()

if confirmacion == "si":
    # Llamado a la función pasando la matriz y las variables de los umbrales definidos al inicio
    total_titulos = contar_titulos_por_criterio(MATRIZ_VIDEOTECA, UMBRAL_CALIFICACION, a_limite)

    # Muestra de los resultados
    print("\n╔════════════════════════════════════════════════════════╗")
    print("║               REPORTE FINAL DE LA VIDEOTECA            ║")
    print("╚════════════════════════════════════════════════════════╝")
    print(f" Criterio 1: Calificación mayor o igual a : {UMBRAL_CALIFICACION}")
    print(f" Criterio 2: Año posterior o igual a      : {a_limite}")
    print("──────────────────────────────────────────────────────────")
    print(" Películas del catálogo que cumplen con ambos criterios:")

    # Bucle para mostrar en el reporte cuáles elementos cumplieron
    if len(peliculas_aceptadas) > 0:
        for pelicula in peliculas_aceptadas:
            print(pelicula)
    else:
        print("  No se encontraron películas que cumplan estas condiciones.")

    print("──────────────────────────────────────────────────────────")
    print(f" Cantidad total de títulos que cumplen: {total_titulos} unidades")
    print("──────────────────────────────────────────────────────────")
    print("╔════════════════════════════════════════════════════════╗")
    print("║                    PROCESO EXITOSO :)                  ║")
    print("╚════════════════════════════════════════════════════════╝")

elif confirmacion == "no":
    print("\n╔════════════════════════════════════════════════════════╗")
    print("║             OPERACIÓN CANCELADA POR EL USUARIO         ║")
    print("╚════════════════════════════════════════════════════════╝")
    print(" Proceso finalizado sin aplicar filtros. :)")

else:
    print("\n:( Entrada no reconocida. Por favor, ejecute el programa e ingrese 'si' o 'no'.")