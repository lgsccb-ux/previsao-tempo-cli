import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def consultar_clima(cidade: str) -> dict:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("Chave de API não configurada! Verifique o arquivo .env.")

    url = "https://openweathermap.org"
    parametros = {
        "q": cidade,
        "appid": api_key,
        "units": "metric",
        "lang": "pt_br"
    }

    try:
        resposta = requests.get(url, params=parametros, timeout=10)
        
        if resposta.status_code == 404:
            raise LookupError(f"Cidade '{cidade}' não encontrada.")
        elif resposta.status_code == 401:
            raise PermissionError("Chave de API inválida ou ainda não ativada.")
        
        resposta.raise_for_status()
        dados = resposta.json()

        return {
            "cidade_oficial": dados["name"],
            "data_hora": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "temperatura": dados["main"]["temp"],
            "sensacao_termica": dados["main"]["feels_like"],
            "umidade": dados["main"]["humidity"],
            "condicao": dados["weather"][0]["description"].capitalize(),
            "vento": dados["wind"]["speed"]
        }

    except requests.exceptions.Timeout:
        raise ConnectionError("Tempo limite de conexão esgotado. Tente novamente.")
    except requests.exceptions.ConnectionError:
        raise ConnectionError("Falha de conexão com a internet.")
