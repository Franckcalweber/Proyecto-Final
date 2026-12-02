
"""
Proyecto Final CS1400 - Información del Viajero
Paso 7: Programación Orientada a Objetos (POO)

Idiomas: Español y Portugués
"""

from ciudad import Ciudad
from utils import (convertir_a_millas, calcular_tiempo_vuelo,
                   calcular_tiempo_auto, calcular_tiempo_pie, formatear_tiempo)
from api import obtener_coordenadas, obtener_clima, obtener_datos_pais
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

def mostrar_bienvenida(idioma):
    if idioma == "es":
        print("""
══════════════════════════════════════════
       🌎 INFORMACIÓN DEL VIAJERO 🌎
══════════════════════════════════════════

¡Bienvenido a tu próxima aventura!

Explora nuevos destinos, descubre diferentes
culturas y planifica tu próximo viaje.

Calcula distancias, estima tiempos de viaje
y descubre información sobre cualquier ciudad.

¡El mundo está a tu alcance!
Tu próximo destino comienza aquí. ✈️

══════════════════════════════════════════
""")

    elif idioma == "pt":
        print("""
══════════════════════════════════════════
       🌎 INFORMAÇÕES DO VIAJANTE 🌎
══════════════════════════════════════════

Bem-vindo à sua próxima aventura!

Explore novos destinos, descubra diferentes
culturas e planeje sua próxima viagem.

Calcule distâncias, estime tempos de viagem
e descubra informações sobre qualquer cidade.

O mundo está ao seu alcance!
Seu próximo destino começa aqui. ✈️

══════════════════════════════════════════
""")


def seleccionar_idioma():
    """Permite elegir el idioma del programa."""
    while True:
        print("\n=== IDIOMA / LÍNGUA ===")
        print("1. Español")
        print("2. Português")

        opcion = input("Seleccione / Escolha: ").strip()

        if opcion == "1":
            return "es"
        elif opcion == "2":
            return "pt"
        else:
            print("Opción inválida / Opção inválida.")


def pedir_texto(mensaje):
    """Valida que el usuario no deje campos vacíos."""
    while True:
        texto = input(mensaje).strip()

        if texto:
            return texto

        print("No puede estar vacío / Não pode ficar vazio.")


def buscar_ciudad(idioma, mensaje):
    """Consulta la API y convierte los datos en un objeto Ciudad."""
    while True:
        nombre = pedir_texto(mensaje)

        datos = obtener_coordenadas(nombre, idioma)

        if datos is None:
            print("Ciudad no encontrada / Cidade não encontrada.")
            return None

        ciudad = Ciudad(
            datos["nombre"],
            datos["pais"],
            datos["lat"],
            datos["lon"]
        )

        print(f"\n{ciudad}")

        confirmar = input(
            "¿Es correcta? / Está correta? (s/n): "
        ).strip().lower()

        if confirmar in ("s", "si", "sí", "sim"):
            return ciudad, datos

        print("Intenta nuevamente / Tente novamente.")


def pedir_unidad(idioma):
    """Permite seleccionar kilómetros o millas."""
    while True:
        if idioma == "es":
            unidad = input(
                "Unidad de distancia (km/millas): "
            ).strip().lower()
        else:
            unidad = input(
                "Unidade de distância (km/milhas): "
            ).strip().lower()

        if unidad == "km":
            return "km"

        if unidad in ("millas", "milhas"):
            return "millas"

        print("Unidad inválida / Unidade inválida.")


def pedir_transporte(idioma):
    """Solicita y valida el medio de transporte."""
    while True:
        if idioma == "es":
            print("\n1. Avión")
            print("2. Carro")
            print("3. A pie")
        else:
            print("\n1. Avião")
            print("2. Carro")
            print("3. A pé")

        opcion = input(
            "Transporte (1/2/3): "
        ).strip()

        if opcion in ("1", "2", "3"):
            return opcion

        print("Opción inválida / Opção inválida.")


def mostrar_informacion(ciudad, datos, idioma):
    """Muestra clima, hora local, capital y moneda."""
    print("\n================================")

    if idioma == "es":
        print("INFORMACIÓN DE LA CIUDAD")
    else:
        print("INFORMAÇÕES DA CIDADE")

    print("================================")
    print(ciudad)

    temperatura = obtener_clima(
        ciudad.latitud,
        ciudad.longitud,
        datos.get("zona_horaria", "auto")
    )

    if temperatura is not None:
        print(f"Temperatura: {temperatura} °C")
    else:
        print("Temperatura: No disponible / Indisponível")

    zona = datos.get("zona_horaria")

    try:
        hora = datetime.now(
            ZoneInfo(zona)
        ).strftime("%H:%M")
        print(f"Hora local: {hora}")
    except (ZoneInfoNotFoundError, ValueError, TypeError):
        print("Hora local: No disponible / Indisponível")

    pais = obtener_datos_pais(datos.get("codigo_pais", ""))

    if pais:
        print(
            f"Capital: {pais.get('capital') or 'No disponible'}"
        )
        print(
            f"Moneda / Moeda: "
            f"{pais.get('moneda') or 'No disponible'} "
            f"{pais.get('simbolo', '')}"
        )
    else:
        print("Datos del país no disponibles.")


def planear_viaje(idioma):
    """Crea objetos Ciudad y calcula distancia y tiempo de viaje."""
    print("\n================================")

    if idioma == "es":
        print("PLANIFICAR VIAJE")
        origen_texto = "Ciudad de origen: "
        destino_texto = "Ciudad de destino: "
    else:
        print("PLANEJAR VIAGEM")
        origen_texto = "Cidade de origem: "
        destino_texto = "Cidade de destino: "

    print("================================")

    nombre_origen = pedir_texto(origen_texto)
    nombre_destino = pedir_texto(destino_texto)

    unidad = pedir_unidad(idioma)
    transporte = pedir_transporte(idioma)

    # Mostrar resumen antes de consultar la API.
    print("\n========== RESUMEN / RESUMO ==========")
    print(f"Origen / Origem: {nombre_origen}")
    print(f"Destino: {nombre_destino}")
    print(f"Unidad / Unidade: {unidad}")
    print(f"Transporte: {transporte}")
    print("======================================")

    try:
        datos_origen = obtener_coordenadas(nombre_origen, idioma)
        if datos_origen is None:
            print("Origen no encontrado / Origem não encontrada.")
            return
        datos_destino = obtener_coordenadas(nombre_destino, idioma)
        if datos_destino is None:
            print("Destino no encontrado / Destino não encontrado.")
            return
    except ConnectionError:
        print("Error de conexión o de API / Erro de conexão ou de API.")
        return

    origen = Ciudad(datos_origen["nombre"], datos_origen["pais"],
                    datos_origen["lat"], datos_origen["lon"])
    destino = Ciudad(datos_destino["nombre"], datos_destino["pais"],
                     datos_destino["lat"], datos_destino["lon"])
    distancia_km = origen.distancia_a(destino)
    vuelo = formatear_tiempo(calcular_tiempo_vuelo(distancia_km))
    auto = formatear_tiempo(calcular_tiempo_auto(distancia_km))
    pie = formatear_tiempo(calcular_tiempo_pie(distancia_km))

    print("\n========== RESULTADOS ==========")
    print(f"Origen / Origem: {origen}")
    print(f"Destino: {destino}")
    if unidad == "km":
        print(f"Distancia: {distancia_km:.2f} km")
    else:
        etiqueta = "millas" if idioma == "es" else "milhas"
        print(f"Distancia: {convertir_a_millas(distancia_km):.2f} {etiqueta}")
    if idioma == "es":
        print(f"Tiempo estimado en avión: {vuelo}")
        print(f"Tiempo estimado en auto: {auto}")
        if transporte == "3":
            print(f"Tiempo estimado a pie: {pie}")
        print("Distancia aproximada en línea recta, no por carretera.")
        print("Los tiempos son teóricos; no garantizan una ruta transitable.")
    else:
        print(f"Tempo estimado de avião: {vuelo}")
        print(f"Tempo estimado de carro: {auto}")
        if transporte == "3":
            print(f"Tempo estimado a pé: {pie}")
        print("Distância aproximada em linha reta, não por estrada.")
        print("Os tempos são teóricos; não garantem uma rota transitável.")
    print("================================")


def consultar_ciudad(idioma):
    mensaje = "Nombre de la ciudad: " if idioma == "es" else "Nome da cidade: "
    try:
        resultado = buscar_ciudad(idioma, mensaje)
        if resultado is None:
            return
        ciudad, datos = resultado
        mostrar_informacion(ciudad, datos, idioma)
    except ConnectionError:
        print("Error de conexión o de API / Erro de conexão ou de API.")
        return


def main():
    """Menú principal del programa."""
    idioma = seleccionar_idioma()

    while True:
        print("\n================================")

        if idioma == "es":
            print("INFORMACIÓN DEL VIAJERO")
            print("1. Planificar viaje")
            print("2. Información de una ciudad")
            print("3. Salir")
        else:
            print("INFORMAÇÕES DO VIAJANTE")
            print("1. Planejar viagem")
            print("2. Informações de uma cidade")
            print("3. Sair")

        print("================================")

        opcion = input("Opción / Opção: ").strip()

        if opcion == "1":
            planear_viaje(idioma)

        elif opcion == "2":
            consultar_ciudad(idioma)

        elif opcion == "3":
            if idioma == "es":
                print("¡Gracias por usar el programa!")
            else:
                print("Obrigado por usar o programa!")
            break

        else:
            print("Opción inválida / Opção inválida.")


if __name__ == "__main__":
    main()

