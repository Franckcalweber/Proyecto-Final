from api import obtener_coordenadas, calcular_tiempo_vuelo,obtener_clima, obtener_hora, obtener_datos_pais
import shutil
from ciudad import Ciudad
from utils import convertir_a_millas
from utils import calcular_tiempo_auto
from utils import formatear_tiempo
largura = shutil.get_terminal_size().columns
print("=" * largura )
print("🎒 MOCHILEIRO 🌎".center(largura))
print("BEM-VINDO AO MOCHILEIRO! / ¡BIENVENIDO A MOCHILEIRO!".center(largura))
print("Explore o mundo com a gente! / ¡Explora el mundo con nosotros!".center(largura))
print("=" * largura)
print(("-"* largura))
print("IDIOMA / LINGUA".center(largura))
print(("-"* largura))
print("\n 1 - Portugues.\n 2 - Espanhol.\n")
while True:
    try:
        idioma = int(input("=>"))
        if idioma in (1,2):
            break
        else:
            print("Opção inválida! Digipte 1 ou 2.")
    except ValueError as erro:
        #print(f"erro:{erro}")
        print("Entrada inválida! Tente novamente.")
        continue

print(("-"* largura))
if idioma == 1:
    mensagem_origem = "digite a cidade de origem:"
    mensagem_destino = "digite a cidade de destino:"
    titulo= "========INFORMACOES DA CIDADE DE DESTINO========"
    mensagem_cidade = "Cidade de destino:"
    mensagem_distancia = "Distância:"
    mensagem_tempo = "Tempo estimado de voo:"
    conector_tempo = "e"
    mensagem_temperatura = "Temperatura no destino:"
    mensagem_graus = "graus"
    mensagem_hora = "Hora no destino:"
    mensagem_capital = "Capital do país de destino:"
    mensagem_idioma = "Idioma do país de destino:"
    mensagem_moeda = "Moeda do país de destino:"     
    mensagem_entrada_invalida = "Entrada inválida! Digite uma cidade."
    mensagem_cidade_invalida = "Cidade inválida! Digite uma cidade válida."   
    mensagem_repetir = "Deseja realizar outra viagem? (s/n): "
    mensagem_erro_conexao = "Erro de conexao! Voltando ao inciai da viagem."
    mensagem_despedida = "Obrigado por nos escolher para estar ao seu lado."
    mensagem_milhas = "milhas"
    mensagem_tempo_carro = "Tempo estimado de carro (linha reta):"
    

else:
    mensagem_origem = "Ingrese su ciudad de origen:"
    mensagem_destino = "Ingrese su ciudade de destino:"
    titulo = "========INFORMACIÓN DE LA CIUDAD DE DESTINO========"
    mensagem_cidade = "Ciudad de destino:"
    mensagem_distancia = "Distancia:"
    mensagem_tempo = "Tiempo estimado de vuelo:"
    conector_tempo = "y"
    mensagem_temperatura = "Temperatura en el destino:"
    mensagem_graus = "grados"
    mensagem_hora = "Hora en el destino:"
    mensagem_capital = "Capital del país de destino:"
    mensagem_idioma = "Idioma del país de destino:"
    mensagem_moeda = "Moneda del país de destino:"
    mensagem_entrada_invalida = "¡Entrada inválida! Ingrese una ciudad."
    mensagem_cidade_invalida = "¡Ciudad inválida! Ingrese una ciudad válida."
    mensagem_repetir = "¿Desea realizar otro viaje? (s/n): "
    mensagem_erro_conexao = "¡Error de conexión! Volviendo al inicio del viaje."
    mensagem_despedida = "Gracias por elegirnos para estar a su lado."
    mensagem_milhas = "millas"
    mensagem_tempo_carro = "Tiempo estimado en auto (línea recta):"
def realisar_viagem():
    while True:# esse while e o da viagem completa 
        while True: # esse while e o da validacao da cidade de origem
                cidade_origem = input(mensagem_origem)
                if not cidade_origem.strip():
                            print(mensagem_entrada_invalida)
                            continue
                dados_origem = obtener_coordenadas(cidade_origem)
                if dados_origem is None:
                    print(mensagem_cidade_invalida)
                    continue
                break

        while True: # esse while valida a cidade de destino
                cidade_destino = input(mensagem_destino)
                if not cidade_destino.strip():
                    print(mensagem_entrada_invalida)
                    continue
                dados_destino = obtener_coordenadas(cidade_destino)
                if  dados_destino is None:
                    print(mensagem_cidade_invalida)
                    continue
                break
                        
        #print(dados_origem)
        #print(dados_destino)
        lat_origem, lon_origem = dados_origem["lat"], dados_origem["lon"]
        lat_destino, lon_destino  = dados_destino["lat"], dados_destino["lon"]
        origem = Ciudad(dados_origem["nombre"], dados_origem["pais"], lat_origem, lon_origem)
        destino = Ciudad(dados_destino["nombre"], dados_destino["pais"], lat_destino, lon_destino)
        #ponto_origem =(lat_origem, lon_origem)
        #ponto_destino = (lat_destino, lon_destino)
        distancia_km = origem.distancia_a(destino)
        distancia_milhas = convertir_a_millas(distancia_km)
        tempo_carro = calcular_tiempo_auto(distancia_km)
        tempo_carro_formatado = formatear_tiempo(tempo_carro)
        print(titulo)
        print()
        print(f"{mensagem_cidade} {dados_destino["nombre"]}")
        print(f"{mensagem_distancia} {distancia_km:.2f} km ({distancia_milhas:.2f} {mensagem_milhas})")
        horas, minutos = calcular_tiempo_vuelo(distancia_km)
        print(f"{mensagem_tempo} {horas} horas {conector_tempo} {minutos} minutos.")
        print(f"{mensagem_tempo_carro} {tempo_carro_formatado}")
        try:
            dados_clima = obtener_clima(lat_destino, lon_destino,)
        except ConnectionError as erro:
             print (mensagem_erro_conexao)
             continue
        #print(dados_clima)
        print(f"{mensagem_temperatura} {dados_clima} {mensagem_graus} C")
        horas_destino = obtener_hora(dados_destino["zona_horaria"])
        print(f"{mensagem_hora} {horas_destino}")
        dados_pais_destino = obtener_datos_pais(dados_destino["codigo_pais"])
        #print(dados_pais_destino)
        print(f"{mensagem_capital} {dados_pais_destino["capital"]}.")
        print(f"{mensagem_idioma} {dados_pais_destino["lingua"]}.")
        print(f"{mensagem_moeda} {dados_pais_destino["moneda"]}.")
        repetir = input(mensagem_repetir)
        if repetir.lower() == "n":
            print()
            print(mensagem_despedida)
            break

realisar_viagem()