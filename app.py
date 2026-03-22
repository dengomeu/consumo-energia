print("============================================")
print("⚡ Calculadora de consumo de energia ⚡")
print("============================================\n")
# 1. Entrada
nome_aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho em watts (w): "))
horasDia = float(input("Digite o tempo médio de uso diário em horas: "))

# 2. Processamento
consumoMensal = (potencia * horasDia * 30) / 1000
custo = consumoMensal * 0.75

# 3. Saída
print("\n" + "="*30)
print ("📊 Resultado final")
print(f"Aparelho: {nome_aparelho}")
print(f"Consumo: {consumoMensal:.2f} kWh/mês")
print(f"Custo: R$ {custo:.2f}")
print("\n" + "="*30)
print("\n✅ Cálculo finalizado com sucesso!")