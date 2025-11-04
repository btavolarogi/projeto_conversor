import requests

def obter_taxa_cambio(base: str, destino: str) -> float:
    """Retorna a taxa de câmbio de `base` → `destino` usando API externa."""
    try:
        url = f"https://open.er-api.com/v6/latest/{base.upper()}"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        dados = resp.json()
        if dados.get("result") != "success":
            raise RuntimeError(f"Falha no retorno da API: {dados}")
        taxas = dados.get("rates", {})
        if destino.upper() not in taxas:
            raise KeyError(f"Moeda destino '{destino}' não encontrada na resposta.")
        return float(taxas[destino.upper()])
    except Exception as e:
        print(f"⚠️ Erro ao obter taxa de câmbio: {e}")
        return None

def converter_moeda():
    """Função para conversão de moedas com taxa dinâmica."""
    while True:
        print("\n💰 Conversor de Moedas\n")
        print('-' * 25)
        print("1. Real (BRL) → Dólar (USD)")
        print("2. Dólar (USD) → Real (BRL)")
        print("3. Voltar ao menu principal")
        print('-' * 25)

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            valor_str = input("\nDigite o valor em Reais: R$ ").strip()
            try:
                valor = float(valor_str)
            except ValueError:
                print("⚠️ Valor inválido. Digite um número.")
                continue

            taxa = obter_taxa_cambio("BRL", "USD")
            if taxa is None:
                print("Não foi possível obter a taxa de câmbio. Tente novamente mais tarde.")
                continue
            convertido = valor * taxa
            print(f"\n💵 {valor:.2f} BRL equivalem a {convertido:.2f} USD (taxa: {taxa:.4f})")

        elif opcao == "2":
            valor_str = input("\nDigite o valor em Dólares: $ ").strip()
            try:
                valor = float(valor_str)
            except ValueError:
                print("⚠️ Valor inválido. Digite um número.")
                continue

            taxa = obter_taxa_cambio("USD", "BRL")
            if taxa is None:
                print("Não foi possível obter a taxa de câmbio. Tente novamente mais tarde.")
                continue
            convertido = valor * taxa
            print(f"\n💵 {valor:.2f} USD equivalem a {convertido:.2f} BRL (taxa: {taxa:.4f})")

        elif opcao == "3":
            break
        else:
            print("⚠️ Opção inválida. Tente novamente.")
            continue

        if not continuar_mesmo_menu():
            break

def converter_temperatura():
    """Função para conversão de temperaturas."""
    while True:
        print("\n🌡️ Conversor de Temperatura\n")
        print('-' * 25)
        print("1. Celsius → Fahrenheit")
        print("2. Fahrenheit → Celsius")
        print("3. Voltar ao menu principal")
        print('-' * 25)

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            temp_str = input("\nDigite a temperatura em °C: ").strip()
            try:
                c = float(temp_str)
            except ValueError:
                print("⚠️ Valor inválido. Digite um número.")
                continue
            f = (c * 9 / 5) + 32
            print(f"\n🌞 {c:.2f}°C equivalem a {f:.2f}°F")

        elif opcao == "2":
            temp_str = input("\nDigite a temperatura em °F: ").strip()
            try:
                f = float(temp_str)
            except ValueError:
                print("⚠️ Valor inválido. Digite um número.")
                continue
            c = (f - 32) * 5 / 9
            print(f"\n❄️ {f:.2f}°F equivalem a {c:.2f}°C")

        elif opcao == "3":
            break
        else:
            print("\n⚠️ Opção inválida. Tente novamente.")
            continue

        if not continuar_mesmo_menu():
            break

def continuar_mesmo_menu() -> bool:
    """Pergunta ao usuário se deseja continuar no mesmo tipo de conversão."""
    while True:
        escolha = input("\nDeseja continuar no mesmo tipo de conversão? (s/n): ").strip().lower()
        if escolha in ("s", "n"):
            return escolha == "s"
        print("\n⚠️ Digite apenas 's' ou 'n'.")

def main():
    """Função principal do programa."""
    print("🔹 Conversor de Moedas e Temperatura 🔹")

    while True:
        print("\nMenu Principal:")
        print('-' * 25)
        print("1. Converter Moedas")
        print("2. Converter Temperatura")
        print("3. Sair")
        print('-' * 25)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            converter_moeda()
        elif opcao == "2":
            converter_temperatura()
        elif opcao == "3":
            print("👋 Encerrando o programa. Até mais!")
            break
        else:
            print("⚠️ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
