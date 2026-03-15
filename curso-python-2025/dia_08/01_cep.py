# %%
import requests # Serve para abrir uma comunicação com outro programa, realizar requisições na web
import json # Usar ela para salvar os dados, nesse caso, dicionário, tratar json de lista/dicionários para arquivos json
from tqdm import tqdm # cria uma barra de progresso

import pandas as pd

# %%
ceps = [
    "01519000",
    "13329120",
    "21870370",
    "14400760",
    "21645522",
    "13600110",
    "21051090", 
    "09656000",
    "53420160",
    "01311902",
    "13476863",
    "19060100",
    "58038200",
]

# API é basicamente um programa conversando com outro programa, pedindo recursos para outro programa

url = "https://viacep.com.br/ws/{cep}/json/" # É uma string / Endereço da requisição {ceps} placeholder
dados = []

for i in tqdm(ceps):  # Antes não tinha o tqdm, era apenas ceps, cria uma barra de progresso
    resposta = requests.get(url.format(cep=i))
    if resposta.status_code == 200:
        dados.append(resposta.json())  # Eu sei que a API devolve é um formato .json, um formato dicionário, então eu posso usar .json()

dados

# %%

dataset = pd.DataFrame(dados)
dataset.to_csv("ceps.csv", sep=";")

# %% 

print(dados)

with open("ceps.json", "w", encoding="utf-8") as open_file:
    json.dump(dados, open_file, ensure_ascii=False, indent=4)

# %%

# Instalando biblioteca tqdm >>>  pip install tqdm