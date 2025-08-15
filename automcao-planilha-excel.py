import pandas as pd

# 1. Ler a planilha Excel
df = pd.read_excel("vendas.xlsx")

# 2. Criar coluna de receita total
df["Receita_Total"] = df["Quantidade"] * df["Preco_Unitario"]

# 3. Criar coluna de comissão (5% sobre a receita)
df["Comissao"] = df["Receita_Total"] * 0.05

# 4. Filtrar vendas acima de R$5000
vendas_altas = df[df["Receita_Total"] > 5000]

print("\n=== Vendas Altas ===")
print(vendas_altas)

# 5. Agrupar por vendedor e somar receita e comissão
resumo_vendedor = df.groupby("Vendedor")[["Receita_Total", "Comissao"]].sum()
print("\n=== Resumo por Vendedor ===")
print(resumo_vendedor)

# 6. Salvar planilhas automatizadas
df.to_excel("vendas_completo.xlsx", index=False)
vendas_altas.to_excel("vendas_altas.xlsx", index=False)
resumo_vendedor.to_excel("resumo_vendedor.xlsx")
