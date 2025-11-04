# 💱🌡️ Conversor de Moedas e Temperatura

Um programa simples em **Python** que permite converter **moedas (Real ↔ Dólar)** e **temperaturas (Celsius ↔ Fahrenheit)**.  
O conversor utiliza uma **API externa** para buscar a taxa de câmbio atualizada em tempo real.

---

## 🚀 Funcionalidades

- Conversão de **Real (BRL)** para **Dólar (USD)** e vice-versa.  
- Conversão de **Celsius ↔ Fahrenheit**.  
- Atualização automática da taxa de câmbio via **API**.  
- Tratamento de erros para entradas inválidas e falhas de conexão.  
- Interface de menu simples e interativa no terminal.

---

## 📦 Instalação

1. **Clone o repositório** (ou baixe o arquivo):
    ```bash
   git clone https://github.com/btavolarogi/projeto_conversor.git

---

2. **Crie um ambiente virtual** (opcional, mas recomendado):
   ```bash
   python -m venv .venv

---

3. **Ative o ambiente virtual**
   ```bash
   Windows:
   .venv\Scripts\activate

   Linux/Mac:
   source .venv/bin/activate

---

4. **Instale as dependências**
   ```bash
   pip install -r requirements.txt

   Caso o arquivo requirements.txt ainda não exista, basta criar um com o seguinte conteúdo:
   
   requests
   
---

## ▶️ Como executar

Execute o programa diretamente pelo terminal:
python conversor.py

Você verá o menu principal com as opções:

🔹 Conversor de Moedas e Temperatura 🔹

Menu Principal:
1. Converter Moedas
2. Converter Temperatura
3. Sair

---

## 🌐 API utilizada

**Exchange Rate API** (open.er-api.com)

Fornece as taxas de câmbio em tempo real sem necessidade de autenticação.

---

## 🧠 Exemplo de uso

💰 Conversor de Moedas

1. Real (BRL) → Dólar (USD)
2. Dólar (USD) → Real (BRL)
3. Voltar ao menu principal

Escolha uma opção: 1
Digite o valor em Reais: R$ 100
💵 100.00 BRL equivalem a 18.95 USD (taxa: 0.1895)

🌡️ Conversor de Temperatura

1. Celsius → Fahrenheit
2. Fahrenheit → Celsius
3. Voltar ao menu principal

Escolha uma opção: 1
Digite a temperatura em °C: 25
🌞 25.00°C equivalem a 77.00°F

---

## 🛠️ Tecnologias utilizadas

Python 3.10+

Requests (para chamadas HTTP)

API pública de câmbio

---

## Autor

Desenvolvido por Giovanna Tavolaro
💼 Projeto educativo para prática de Python e uso de APIs.

GitHub: @btavolarogi

www.linkedin.com/in/giovanna-tavolaro-720517340
