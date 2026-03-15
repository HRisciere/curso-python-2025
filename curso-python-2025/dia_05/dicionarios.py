# %%

lista = [2, 132, "henrique", ["ds", "de", "da"], True]

list[2]

# %%

# Dicionários são CONJUNTO DE PARES, uma DUPLA, SEMPRE DOIS, de chave/valor
# Eu tenho uma chave que corresponde a um valor associado, apenas 1 valor associado

# Criando um DICIONÁRIO
# O DICIONÁrio É MUTÁVEL

dados_henrique = {"nome":"henrique", 
                  "filhos":False, 
                  "formacao":["estatística", "bigdata datascience"],
                  "cargos":[
                      {"nome": "ds jr.", "empresa": "tapps"},
                      {"nome": "ds pl.", "empresa": "sas"},
                      {"nome": "ds sr.", "empresa": "boticario"},
                      {"nome": "ds espec.", "empresa": "via varejo"}
                  ]}  #Tenho um DICIONÁRIO "dados_henrique". Um par chave/valor, a chave é o "nome", o valor associado a essa é  "henrique"


# Cada elemento da lista acima, é um dicionário

print(dados_henrique)

# %%
# Acessando um valor de uma determinada chave

dados_henrique["nome"] # Para acessar um valor de uma determinada chave, basta colocar o nome da chave

# As CHAVES só podem ser de 2 tipos, STRING, INTEIRO e FLOAT
# Os VALORES podem ser de QUALQUER TIPO

# %%

print(dados_henrique["formacao"][-1])
print(dados_henrique["cargos"][-1]["empresa"]) # É muito utiliado e PANDAS

# %%

print(dados_henrique["cargos"][-1]["nome"])

# DICIONÁRIO É MUITO UTILIZADO EM API e PANDAS

# %% 
# Adicionando um chave nova em um dicionário já criado

dados_henrique["estado civil"] = "casado"

print(dados_henrique["estado civil"])

# %%

# Se eu tenho um dicionário, como eu faço para descobrir os nomes das chaves?

print("Chaves:", dados_henrique.keys()) # Retorna uma LISTA com as chaves do dicionário
print("Valores:", dados_henrique.values()) # Retorna uma LISTA com os valores do dicionário
print("Items: ", dados_henrique.items()) # Retorna uma LISTA de TUPLAS que tem a chave na primeira posição e o valor na segunda 

# %%
# Acessando o dicionário utilizando for

for i in dados_henrique:
    print(i, "->", dados_henrique[i])

# %%
# Outra maneira de acessar o dicionário 
# (chave, valor) <<< é considerado um elemento só. Se quiser, pode tirar os parênteses, normalmente é sem eles
for (chave, valor) in dados_henrique.items():
    print(chave, "->", valor)

# %%

dados_henrique["estado civil"] = "Solteiro"
dados_henrique["fodase"] = None # Valor Nulo
dados_henrique