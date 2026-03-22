# Projeto – Calculadora de Consumo Elétrico

Este projeto em Python foi criado para praticar o ciclo **Entrada → Processamento → Saída** e a aplicação de fórmulas matemáticas.

O programa solicita o **nome do aparelho**, a sua **potência em watts** e o **tempo médio de uso diário**. Com isso, ele calcula o consumo mensal em kWh e mostra a estimativa de gasto de energia e o custo na conta de luz.

---

### 🧮 Lógica e Estrutura
O código foi estruturado em três etapas principais:

1. **Entrada:** Coleta dos dados digitados pelo usuário.
2. **Processamento:**
   - Cálculo do consumo: `consumoMensal = (potencia * horasDia * 30) / 1000`
   - Cálculo do custo: Multiplicação do consumo por uma taxa fixa de R$ 0,75.
3. **Saída:** Exibição do painel de resultados formatado na tela.

### 🚀 Instruções de uso
1. Certifique-se de ter o Python instalado.
2. Abra o terminal na pasta do projeto.
3. Execute o comando: `python app.py`
4. Siga as instruções na tela para inserir os dados do aparelho.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)