from clima_api import consultar_clima
from armazenamento import carregar_historico, salvar_historico
from utils import (
    validar_entrada_texto,
    exibir_registro,
    ordenar_e_filtrar_historico,
    gerar_relatorio_geral
)

def menu():
    historico = carregar_historico()

    while True:
        print("\n=== 🌤️ MENU PREVISÃO DO TEMPO ===")
        print("1. Consultar previsão de nova cidade")
        print("2. Ver histórico de uma cidade")
        print("3. Listar todas as cidades consultadas")
        print("4. Exportar relatório com médias e totais")
        print("5. Sair")

        opcao = input("\nEscolha uma opção (1-5): ").strip()

        if opcao == "1":
            try:
                cidade_input = validar_entrada_texto(input("Digite o nome da cidade: "))
                registro = consultar_clima(cidade_input)
                nome_chave = registro["cidade_oficial"]

                if nome_chave not in historico:
                    historico[nome_chave] = []
                
                historico[nome_chave].append(registro)
                salvar_historico(historico)
                exibir_registro(nome_chave, registro)

            except (ValueError, LookupError, PermissionError, ConnectionError) as erro:
                print(f"\n❌ Erro: {erro}")

        elif opcao == "2":
            if not historico:
                print("\n⚠️ O histórico ainda está vazio.")
                continue

            try:
                busca = validar_entrada_texto(input("Digite o nome da cidade: "))
                cidade_encontrada = next(
                    (c for c in historico if c.lower() == busca.lower()), None
                )

                if not cidade_encontrada:
                    print(f"\n⚠️ Nenhum histórico encontrado para '{busca}'.")
                    continue

                limite_str = input("Quantos últimos registros deseja ver? (Enter para todos): ").strip()
                limite = int(limite_str) if limite_str.isdigit() else None

                registros = ordenar_e_filtrar_historico(historico[cidade_encontrada], limite)
                for reg in registros:
                    exibir_registro(cidade_encontrada, reg)

            except ValueError as erro:
                print(f"\n❌ Erro: {erro}")

        elif opcao == "3":
            if not historico:
                print("\n⚠️ Nenhuma cidade consultada ainda.")
            else:
                print("\n📋 Cidades no histórico:")
                for cidade, lista in historico.items():
                    print(f" - {cidade} ({len(lista)} consulta(s))")

        elif opcao == "4":
            relatorio = gerar_relatorio_geral(historico)
            print("\n" + relatorio)
            if historico:
                with open("relatorio_clima.txt", "w", encoding="utf-8") as f:
                    f.write(relatorio)
                print("\n✅ Relatório salvo em 'relatorio_clima.txt'!")

        elif opcao == "5":
            print("\nEncerrando aplicação. Até logo!")
            break

        else:
            print("\n⚠️ Opção inválida! Digite um número de 1 a 5.")

if __name__ == "__main__":
    menu()
