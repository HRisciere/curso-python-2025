# %%


dados_henrique = [32, 1, "Casado", "dev goLang"]
dados_henrique

# %%
# TUPLA é uma LISTA IMUTÁVEL, NÃO consegue alterar um elemento dela

dados_henrique.append("3500") # Alterei a lista
dados_henrique[0] = 18
dados_henrique

# %%
# tuplas_henrique = 32, 1, "Casado", "dev goLang" << Outra maneira de definir TUPLA
tupla_henrique = (32, 1, "Casado", "dev goLang", ["Maria", "Antônia"]) # Definindo uma TUPLA
print(type(tupla_henrique))
print(tupla_henrique)

# %%

# tupla_henrique[0] = 28   << Não é possível fazer isso na TUPLA

tupla_henrique[-1].append("Ana")  # Eu estou alterando a LISTA que está dentro da TUPLA
# Se eu tenho DENTRO DA TUPLA, um objeto MUTÁVEL, eu posso ffazer isso
print(tupla_henrique)