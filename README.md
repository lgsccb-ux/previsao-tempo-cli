# Previsão do Tempo CLI

Aplicação em Python que consulta a previsão do tempo de qualquer cidade usando a API pública do OpenWeatherMap e salva o histórico de buscas em um arquivo local.

## Tecnologias Utilizadas
* Python 3
* Biblioteca `requests`
* Biblioteca `python-dotenv`
* API OpenWeatherMap

## Como Instalar e Rodar o Projeto

1. Baixe o projeto e entre na pasta:
   git clone https://github.com
   cd previsao-tempo-cli

2. Crie e ative o ambiente virtual:
   python -m venv venv
   .\venv\Scripts\Activate.ps1

3. Instale as bibliotecas necessárias:
   pip install -r requirements.txt

4. Configure sua chave de API:
   Crie um arquivo chamado `.env` na pasta principal e coloque sua chave do OpenWeatherMap:
   OPENWEATHER_API_KEY=sua_chave_aqui

5. Execute o programa:
   python main.py

## Exemplo de Saída

========================================
📍 CIDADE: VARGINHA
========================================
📅 Data/Hora:        27/11/2026 17:10:00
🌡️ Temperatura:      24.5 °C
🤔 Sensação Térmica: 24.8 °C
💧 Umidade:          65%
☁️ Condição:         Nublado
💨 Vento:            3.6 m/s
----------------------------------------
