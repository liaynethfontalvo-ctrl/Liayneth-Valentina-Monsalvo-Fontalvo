# Nombre del estudiante: Liayneth Monsalvo Fontalvo
# Grupo: 213022_66
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: autoría propia


def crear_catalogo_videoteca() -> list[list]:
    """Crea y retorna una matriz con al menos 7 títulos del catálogo."""
    return [
        ["Interestelar", 2014, 9.0, "Ciencia ficción"],
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia ficción"],
        ["El Padrino", 1972, 9.5, "Drama"],
        ["Oppenheimer", 2023, 8.6, "Biografía"],
        ["Spider-Man: Un Nuevo Universo", 2018, 8.7, "Animación"],
        ["Parásitos", 2019, 8.9, "Suspenso"],
        ["Matrix", 1999, 9.1, "Acción"],
        ["La Llegada", 2016, 8.2, "Ciencia ficción"],
    ]


def contar_titulos_por_criterios(
    catalogo: list[list], umbral_calificacion: float, anio_limite: int
) -> tuple[int, list[str]]:
    """
    Cuenta cuántos títulos cumplen simultáneamente:
    - Calificación >= umbral_calificacion
    - Año de lanzamiento >= anio_limite
    """
    contador = 0
    titulos_seleccionados = []

    for pelicula in catalogo:
        titulo = pelicula[0]
        anio_lanzamiento = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1
            titulos_seleccionados.append(
                f"{titulo} ({anio_lanzamiento}, Nota: {calificacion})"
            )

    return contador, titulos_seleccionados


def mostrar_catalogo(catalogo: list[list]) -> None:
    """Muestra en consola todos los registros de la matriz del catálogo."""
    print("\n--- CATÁLOGO COMPLETO DE LA VIDEOTECA ---")
    for idx, pelicula in enumerate(catalogo, start=1):
        titulo, anio, calificacion, genero = pelicula
        print(f"{idx}. {titulo} | Año: {anio} | Calificación: {calificacion}/10 | Género: {genero}")


def solicitar_flotante(mensaje: str, minimo: float, maximo: float) -> float:
    """Solicita y valida un número decimal dentro de un rango definido."""
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"Por favor, ingrese un valor entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada no válida. Debe ingresar un número.")


def solicitar_entero(mensaje: str) -> int:
    """Solicita y valida un año entero."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada no válida. Debe ingresar un año entero (ej. 2018).")


def main() -> None:
    catalogo = crear_catalogo_videoteca()
    mostrar_catalogo(catalogo)

    print("\n--- DEFINICIÓN DE CRITERIOS ---")
    umbral = solicitar_flotante("Ingrese el umbral mínimo de calificación (1 a 10): ", 1.0, 10.0)
    anio_limite = solicitar_entero("Ingrese el año límite de lanzamiento (ej. 2018): ")

    total, coincidencias = contar_titulos_por_criterios(catalogo, umbral, anio_limite)

    print("\n--- RESULTADO DEL ANÁLISIS ---")
    print(f"Total de títulos que cumplen ambos criterios: {total}")
    if coincidencias:
        print("Títulos que cumplen:")
        for item in coincidencias:
            print(f"  - {item}")


if __name__ == "__main__":
    main()