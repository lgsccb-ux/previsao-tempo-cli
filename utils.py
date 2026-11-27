from datetime import datetime

def validar_entrada_texto(texto: str) -> str:
    limpo = texto.strip()
    if not limpo:
        raise ValueError("A entrada não pode ficar vazia.")
    return limpo

def exibir_registro(cidade: str, registro: dict) -> None:
    print("\n" + "=" * 40)
    print(f"📍 CIDADE: {cidade.upper()}")
    print("=" * 40)
    print(f"📅 Data/Hora:        {registro['data_hora']}")
    print(f"🌡️ Temperatura:      {registro['temperatura']:.1f} °C")
    print(f"🤔 Sensação Térmica: {registro['sensacao_termica']:.1f} °C")
    print(f"💧 Umidade:          {registro['umidade']}%")
    print(f"☁️ Condição:         {registro['condicao']}")
    print(f"💨 Vento:            {registro['vento']} m/s")
    print("-" * 40)

def ordenar_e_filtrar_historico(registros: list, limite: int = None) -> list:
    ordenados = sorted(
        registros,
        key=lambda x: datetime.strptime(x["data_hora"], "%d/%m/%Y %H:%M:%S"),
        reverse=True
    )
    if limite and limite > 0:
        return ordenados[:limite]
    return ordenados

def calcular_media_temperatura(registros: list) -> float:
    if not registros:
        return 0.0
    soma = sum(r["temperatura"] for r in registros)
    return soma / len(registros)

def gerar_relatorio_geral(historico: dict) -> str:
    if not historico:
        return "Nenhum dado disponível para gerar relatório."

    linhas = ["=== RELATÓRIO GERAL DE CONSULTAS CLIMÁTICAS ===\n"]
    total_geral = 0

    for cidade, registros in historico.items():
        qtd = len(registros)
        total_geral += qtd
        media_temp = calcular_media_temperatura(registros)
        linhas.append(f"Cidade: {cidade}")
        linhas.append(f"  - Total de consultas: {qtd}")
        linhas.append(f"  - Média de temperatura: {media_temp:.1f} °C\n")

    linhas.append(f"TOTAL GERAL DE CONSULTAS: {total_geral}")
    return "\n".join(linhas)
