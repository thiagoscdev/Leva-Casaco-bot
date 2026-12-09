import sys
from pathlib import Path
from pprint import pprint
from zoneinfo import ZoneInfo
from datetime import datetime
import requests
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import open_weather_key

lat = -23.562187 #chamar atributo do usuario
lon = -46.472382 #chamar atributo do usuario

URL = 'https://api.openweathermap.org/data/4.0/onecall/timeline/1h'

FUSO_HORARIO = ZoneInfo("America/Sao_Paulo")

def converter_data_hora(timestamp):
    """Converte Unix timestamp para data e hora de São Paulo."""
    data_hora = datetime.fromtimestamp(
        timestamp,
        FUSO_HORARIO
    )
    return data_hora.strftime('%d/%m/%Y %H:%M')

def consultar_previsao(latitude, longitude):
    """Consulta a OpenWeather e converte os horários dos registros."""
    parametros = {
        'lat': latitude,
        'lon': longitude,
        'units': 'metric',
        'lang': 'pt_br',
        'appid': open_weather_key
    }

    try:
        resposta = requests.get(URL, params=parametros, timeout=15)
        resposta.raise_for_status()
        dados = resposta.json()
        # Percorre todos os registros horários
        for registro in dados.get('data', []):
            timestamp = registro.get('dt')
            if timestamp is not None:
                registro['data_hora'] = converter_data_hora(timestamp)

        return dados

    except requests.exceptions.RequestException as erro:
        print(f'Erro na requisição OpenWeather: {erro}')
        return None

    except ValueError as erro:
        print(f'Erro ao interpretar resposta JSON: {erro}')
        return None

def consultar_alertas(id_alerta):
    alertas = list()
    for x in id_alerta:
        requisicao = requests.get(f'https://api.openweathermap.org/data/4.0/onecall/alert/{x}?appid={open_weather_key}')
        dados = requisicao.json()
        alerta = dados['description'][0]['description']
        alertas.append(alerta)
    return alertas

# Execução para teste
if __name__ == '__main__':
    dados = consultar_previsao(lat, lon)

    if dados:
        '''print('Previsão meteorológica OpenWeather:')
        print(f'Localização: {dados["lat"]}, {dados["lon"]}')
        print(f'Fuso horário: {dados["timezone"]}')'''
        print('-------------------------------------------------------------------------------')
        alertas = consultar_alertas(dados['data'][0]['alerts'])
        registros = dados['data']
        # Exibe todos os registros com os horários convertidos
        
        pprint(registros, sort_dicts=False)
        print("="*32)
        for x in alertas:
            print('='*35)
            print(f'ALERTA')
            print(x)
            print('='*35)

#padronizar quais dados serão usados, ai dá o retorno
