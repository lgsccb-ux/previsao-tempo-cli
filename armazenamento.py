import json
import os

ARQUIVO_HISTORICO = "historico.json"

def carregar_historico() -> dict:
    if not os.path.exists(ARQUIVO_HISTORICO):
        return {}
    try:
        with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️ Aviso: Arquivo de histórico corrompido ou ilegível. Iniciando histórico vazio.")
        return {}

def salvar_historico(historico: dict) -> None:
    try:
        with open(ARQUIVO_HISTORICO, "w", encoding="utf-8") as f:
            json.dump(historico, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"❌ Erro ao salvar o histórico: {e}")
