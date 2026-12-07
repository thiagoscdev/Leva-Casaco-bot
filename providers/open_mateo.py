#ele carrega dados pré-estabelecidos, mas preciso das coordenadas dadas pelo usuário
#tarefas: Carregar as coordenadas do objeto User; filtras quais informações serão carregadas da API, fazer a filtragem de horarios retornados

import openmeteo_requests

import pandas as pd
import requests_cache
from retry_requests import retry

# configuração da API em cachê e retorno de erro
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
#variveis de endpoint da api e o que vai requisitar dela, no caso os dados importantes de temperatura
url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": -23.514938,
	"longitude": -46.610504,
	"hourly": ["temperature_2m", "apparent_temperature", "precipitation_probability", "rain"],
	"current": ["temperature_2m", "apparent_temperature", "rain", "precipitation"],
	"forecast_days": 1,
}
responses = openmeteo.weather_api(url, params = params)

# Process first location. Add a for-loop for multiple locations or weather models
#primeiro carrega a localização, multiplas localizações ou os modelos atmosféricos
response = responses[0]
print(f"Coordinates: {abs(response.Latitude())}°{'S' if response.Latitude() < 0 else 'N'} {abs(response.Longitude())}°{'W' if response.Longitude() < 0 else 'E'}")
print(f"Elevation: {response.Elevation()} m asl")
print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

#aqui carrega os dados pedidos
# Process current data. The order of variables needs to be the same as requested.
current = response.Current()
current_temperature_2m = current.Variables(0).Value()
current_apparent_temperature = current.Variables(1).Value()
current_rain = current.Variables(2).Value()
current_precipitation = current.Variables(3).Value()

#aqui mostra os dados atuais
print(f"\nCurrent time: {current.Time()}")
print(f"Current temperature_2m: {current_temperature_2m}")
print(f"Current apparent_temperature: {current_apparent_temperature}")
print(f"Current rain: {current_rain}")
print(f"Current precipitation: {current_precipitation}")

# Process hourly data. The order of variables needs to be the same as requested.
hourly = response.Hourly()
hourly_temperature_2m = hourly.Variables(0).ValuesAsNumpy()
hourly_apparent_temperature = hourly.Variables(1).ValuesAsNumpy()
hourly_precipitation_probability = hourly.Variables(2).ValuesAsNumpy()
hourly_rain = hourly.Variables(3).ValuesAsNumpy()

hourly_data = {
	"date": pd.date_range(
		start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
		end =  pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
		freq = pd.Timedelta(seconds = hourly.Interval()),
		inclusive = "left"
	)
}

hourly_data["temperature_2m"] = hourly_temperature_2m
hourly_data["apparent_temperature"] = hourly_apparent_temperature
hourly_data["precipitation_probability"] = hourly_precipitation_probability
hourly_data["rain"] = hourly_rain

hourly_dataframe = pd.DataFrame(data = hourly_data)

#aqui mostra a tabela com todos os horarios, das 00h até 23h
print("\nHourly data\n", hourly_dataframe)
