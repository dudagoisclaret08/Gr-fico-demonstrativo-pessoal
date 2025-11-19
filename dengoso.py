import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Tema do Seaborn
sns.set(style="whitegrid")

#### 1
# dados = {
#     "Doce": ["Brigadeiro", "Beijinho", "Cupcake", "Brownie", "Trufa", "Cookies"],
#     "Quantidade_Vendida": [150, 120, 90, 80, 110, 140],
#     "Preco_Unitario": [2.50, 2.00, 5.00, 4.50, 3.50, 3.00]
# }

# df = pd.DataFrame(dados)
# df["Faturamento"] = df["Quantidade_Vendida"] * df["Preco_Unitario"]

# print(df)

# ##2

# plt.figure(figsize=(9,5))
# sns.barplot(x="Doce", y="Quantidade_Vendida", data=df)
# plt.title("Quantidade Vendida por Tipo de Doce")
# plt.xlabel("Tipo de Doce")
# plt.ylabel("Quantidade Vendida")
# plt.tight_layout()
# plt.show()


## 3

# plt.figure(figsize=(9,5))
# sns.barplot(x="Doce", y="Faturamento", data=df)
# plt.title("Faturamento por Tipo de Doce")
# plt.xlabel("Tipo de Doce")
# plt.ylabel("Faturamento (R$)")
# plt.tight_layout()
# plt.show()


# ####4

# df_ordenado = df.sort_values(by="Quantidade_Vendida", ascending=True)

# plt.figure(figsize=(9,5))
# plt.barh(df_ordenado["Doce"], df_ordenado["Quantidade_Vendida"])
# plt.title("Ranking dos Doces Mais Vendidos")
# plt.xlabel("Quantidade Vendida")
# plt.ylabel("Tipo de Doce")
# plt.tight_layout()
# plt.show()

# #5
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"]
vendas_mes = [540, 600, 580, 620, 700, 750]

plt.figure(figsize=(9,5))
plt.plot(meses, vendas_mes, marker="o")
plt.title("Vendas Mensais Totais")
plt.xlabel("Mês")
plt.ylabel("Quantidade Vendida")
plt.grid(True)
plt.tight_layout()
plt.show()


